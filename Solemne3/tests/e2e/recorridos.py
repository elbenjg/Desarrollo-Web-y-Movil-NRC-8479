# Ejecuta las pruebas del protocolo desde el frontend con Chrome (Playwright) y guarda el registro y las evidencias numeradas.
# Uso: py tests\e2e\recorridos.py RUN01 [--viewport escritorio|movil] [--solo-criticas] [--pruebas P03,P04] [--sin-reiniciar]
import argparse
import hashlib
import hmac
import json
import os
import platform
import re
import subprocess
import sys
import time
import traceback
import uuid
from datetime import datetime, timezone
from pathlib import Path

import httpx
from playwright.sync_api import TimeoutError as TiempoAgotado
from playwright.sync_api import sync_playwright
from pymongo import MongoClient

from plan import CRITICAS, PRUEBAS, VERSION_PROTOCOLO

RAIZ = Path(__file__).resolve().parents[2]
VERSION = (RAIZ / "VERSION").read_text(encoding="utf-8").strip()
WEB = "http://127.0.0.1:5500"
API = "http://127.0.0.1:8000/api/v1"
CLAVE = "Demo1234"
LIMITE_GENERAL = "600"
SERVICIOS = ["gateway", "auth", "inventory", "orders", "clients", "payments", "graphql", "analytics"]
VIEWPORTS = {
    "escritorio": {"viewport": {"width": 1366, "height": 768}},
    "movil": {
        "viewport": {"width": 390, "height": 844},
        "device_scale_factor": 3,
        "is_mobile": True,
        "has_touch": True,
        "user_agent": "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Mobile Safari/537.36",
    },
}
CUENTAS = {
    "admin": "admin@frionatural.cl",
    "dueno": "dueno@frionatural.cl",
    "cajero": "cajero@frionatural.cl",
    "despacho": "despacho@frionatural.cl",
    "ana": "ana@correo.cl",
    "pedro": "pedro@correo.cl",
}
ENVIO = {"comuna": "Maipú", "direccion": "Av. Pajaritos 1234", "region": "Metropolitana", "provincia": "Santiago"}
SENSIBLES = re.compile(r'("(?:password|clave|access_token|token)"\s*:\s*)"[^"]*"')

mongo = MongoClient("mongodb://localhost:27018", tz_aware=True)


class Fallo(Exception):
    pass


class Bloqueo(Exception):
    pass


def ahora_iso():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def compose(*args, env=None):
    return subprocess.run(["docker", "compose", *args], cwd=RAIZ, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env=env)


def esperar(condicion, segundos, mensaje):
    limite = time.time() + segundos
    while time.time() < limite:
        try:
            if condicion():
                return
        except Exception:
            pass
        time.sleep(0.5)
    raise Bloqueo(mensaje)


def gateway_listo():
    return httpx.get("http://127.0.0.1:8000/health", timeout=2).status_code == 200


def servicio_listo(ruta="/products"):
    return httpx.get(API + ruta, timeout=3).status_code == 200


def sanitizar(texto, limite=4000):
    if texto is None:
        return None
    texto = SENSIBLES.sub(r'\1"<oculto>"', texto)
    return texto if len(texto) <= limite else texto[:limite] + " …(recortado)"


def rut_valido(numero):
    suma, factor = 0, 2
    for digito in reversed(str(numero)):
        suma += int(digito) * factor
        factor = 2 if factor == 7 else factor + 1
    dv = 11 - suma % 11
    dv = "0" if dv == 11 else "K" if dv == 10 else str(dv)
    cuerpo = f"{numero:,}".replace(",", ".")
    return f"{cuerpo}-{dv}"


class Ejecucion:
    def __init__(self, args, navegador):
        self.id = args.run
        self.viewport = args.viewport
        self.navegador = navegador
        self.carpeta = RAIZ / "evidencias" / VERSION / self.id
        self.carpeta.mkdir(parents=True, exist_ok=True)
        self.tokens = {}
        self.estado = {}
        self.resultados = []
        self.sufijo = self.id.lower()

    def token(self, cuenta, forzar=False):
        if forzar or cuenta not in self.tokens:
            r = httpx.post(f"{API}/auth/login", json={"email": CUENTAS.get(cuenta, cuenta), "password": CLAVE},
                           headers={"X-Correlation-Id": f"aux-{uuid.uuid4().hex[:12]}"}, timeout=10)
            if r.status_code != 200:
                raise Bloqueo(f"No se pudo obtener la sesión auxiliar de {cuenta}: {r.status_code} {r.text}")
            self.tokens[cuenta] = r.json()
        return self.tokens[cuenta]

    def olvidar(self, cuenta):
        self.tokens.pop(cuenta, None)


class Prueba:
    def __init__(self, ejecucion, ficha):
        self.ej = ejecucion
        self.ficha = ficha
        self.id = ficha["id"]
        self.carpeta = ejecucion.carpeta / self.id
        self.carpeta.mkdir(exist_ok=True)
        self.evidencias = []
        self.observado = []
        self.red = []
        self.cids = set()
        self.contextos = []
        self.inicio = datetime.now(timezone.utc)

    def pagina(self, cuenta=None):
        contexto = self.ej.navegador.new_context(**VIEWPORTS[self.ej.viewport], locale="es-CL")
        if cuenta:
            datos = self.ej.token(cuenta)
            sesion = {"token": datos["access_token"], "roles": datos["roles"], "correo": CUENTAS.get(cuenta, cuenta),
                      "expira": int(time.time() * 1000) + datos["expires_in"] * 1000}
            contexto.add_init_script(
                "if (!sessionStorage.getItem('fn_inyectada')) {"
                "sessionStorage.setItem('fn_inyectada', '1');"
                f"sessionStorage.setItem('fn_sesion', {json.dumps(json.dumps(sesion))});"
                "}")
        self.contextos.append(contexto)
        pagina = contexto.new_page()
        pagina.on("response", self._anotar_respuesta)
        return pagina

    def _anotar_respuesta(self, respuesta):
        solicitud = respuesta.request
        if not solicitud.url.startswith(API) or solicitud.method == "OPTIONS":
            return
        cid = solicitud.headers.get("x-correlation-id", "")
        self.cids.add(cid)
        self.red.append({"hora": ahora_iso(), "metodo": solicitud.method, "ruta": solicitud.url[len(API):], "estado": respuesta.status,
                         "cid": cid, "cuerpo_solicitud": sanitizar(solicitud.post_data), "_respuesta": respuesta})

    def solicitudes(self, metodo=None, ruta=None, desde=0):
        return [r for r in self.red[desde:] if (not metodo or r["metodo"] == metodo) and (not ruta or re.search(ruta, r["ruta"]))]

    def api(self, metodo, ruta, cuenta=None, cuerpo=None, contenido=None, cabeceras=None):
        cid = f"aux-{self.ej.sufijo}-{self.id.lower()}-{uuid.uuid4().hex[:8]}"
        self.cids.add(cid)
        encabezados = {"X-Correlation-Id": cid, **(cabeceras or {})}
        if cuenta:
            encabezados["Authorization"] = "Bearer " + self.ej.token(cuenta)["access_token"]
        return httpx.request(metodo, API + ruta, json=cuerpo, content=contenido, headers=encabezados, timeout=15)

    def nueva_evidencia(self, tipo, descripcion, extension):
        numero = len(self.evidencias) + 1
        eid = f"{self.ej.id}-{self.id}-E{numero}"
        archivo = self.carpeta / f"{eid}-{tipo}.{extension}"
        self.evidencias.append({"id": eid, "tipo": tipo, "descripcion": descripcion, "archivo": archivo.relative_to(RAIZ).as_posix()})
        return archivo

    def captura(self, pagina, descripcion):
        pagina.wait_for_timeout(300)
        pagina.screenshot(path=self.nueva_evidencia("captura", descripcion, "jpg"), type="jpeg", quality=55, full_page=True)

    def datos(self, descripcion, contenido):
        archivo = self.nueva_evidencia("datos", descripcion, "json")
        archivo.write_text(json.dumps(contenido, ensure_ascii=False, indent=2, default=str), encoding="utf-8")

    def ok(self, condicion, texto):
        if not condicion:
            raise Fallo(texto)
        self.observado.append(texto)

    def anotar(self, texto):
        self.observado.append(texto)

    def texto(self, pagina, selector, contiene, segundos=15):
        try:
            pagina.locator(selector).filter(has_text=contiene).first.wait_for(timeout=segundos * 1000)
        except TiempoAgotado:
            visto = pagina.locator(selector).first.inner_text(timeout=1000) if pagina.locator(selector).count() else "(no existe)"
            raise Fallo(f"Se esperaba \"{contiene}\" en {selector}; se vio: \"{visto.strip()[:200]}\"")
        self.observado.append(f"La pantalla muestra \"{contiene}\" en {selector}.")

    def cerrar(self):
        entradas = []
        for r in self.red:
            cuerpo = "(flujo SSE)" if r["ruta"].startswith("/dispatch/events") else None
            if cuerpo is None:
                try:
                    cuerpo = sanitizar(r["_respuesta"].text())
                except Exception:
                    cuerpo = "(sin cuerpo disponible)"
            entradas.append({k: v for k, v in r.items() if not k.startswith("_")} | {"cuerpo_respuesta": cuerpo})
        if entradas:
            archivo = self.nueva_evidencia("red", "Solicitudes del frontend al API Gateway durante la prueba (sin credenciales)", "json")
            archivo.write_text(json.dumps(entradas, ensure_ascii=False, indent=2), encoding="utf-8")
        for contexto in self.contextos:
            try:
                contexto.close()
            except Exception:
                pass
        desde = self.inicio.strftime("%Y-%m-%dT%H:%M:%SZ")
        salida = compose("logs", "--no-log-prefix", "--since", desde, *SERVICIOS).stdout
        cids = {c for c in self.cids if c}
        lineas = sorted(l for l in salida.splitlines() if any(f"cid={c}" in l for c in cids))
        if lineas:
            archivo = self.nueva_evidencia("logs", "Líneas de los logs de los contenedores con los identificadores de correlación de la prueba", "txt")
            archivo.write_text("\n".join(lineas) + "\n", encoding="utf-8")


def login_ui(t, pagina, correo, clave=CLAVE):
    pagina.goto(f"{WEB}/iniciar_sesion.html")
    pagina.fill("#input-login-correo", correo)
    pagina.fill("#input-login-clave", clave)
    pagina.click("#form-login button[type=submit]")


def esperar_url(t, pagina, patron, segundos=15):
    try:
        pagina.wait_for_url(re.compile(patron), timeout=segundos * 1000)
    except TiempoAgotado:
        raise Fallo(f"Se esperaba llegar a {patron}; la página quedó en {pagina.url}")
    t.anotar(f"La página llega a {pagina.url.replace(WEB, '')}.")


def fila_producto(pagina, id_producto):
    return pagina.locator("#cuerpo-inventario tr").nth(id_producto - 1)


def producto(id_producto):
    return mongo.fn_inventory.products.find_one({"id": id_producto}, {"_id": 0})


def firmar_aviso(cuerpo):
    token = (RAIZ / ".runtime" / "vault-token").read_text().strip()
    clave = httpx.get("http://127.0.0.1:8200/v1/secret/data/payments", headers={"X-Vault-Token": token},
                      timeout=5).json()["data"]["data"]["provider_webhook_secret"]
    return hmac.new(clave.encode(), cuerpo, hashlib.sha256).hexdigest()


def aviso_proveedor(t, referencia, monto, estado="APROBADO", event_id=None):
    event_id = event_id or uuid.uuid4().hex
    cuerpo = json.dumps({"event_id": event_id, "provider_ref": referencia, "estado": estado, "monto": monto}).encode()
    r = t.api("POST", "/payments/webhook", contenido=cuerpo,
              cabeceras={"Content-Type": "application/json", "X-Provider-Signature": firmar_aviso(cuerpo)})
    return event_id, cuerpo, r


def pedido_pagado_por_api(t, items):
    pedido = t.api("POST", "/orders", "ana", {"items": items, "envio": ENVIO}).json()
    pago = t.api("POST", "/payments", "ana", {"order_id": pedido["id"], "metodo": "Webpay"}).json()
    aviso_proveedor(t, pago["provider_ref"], pago["monto"])
    return pedido


# ---------------- Pruebas ----------------

def p01(t):
    pagina = t.pagina()
    login_ui(t, pagina, CUENTAS["admin"])
    esperar_url(t, pagina, r"inventario\.html")
    t.texto(pagina, "#top-auth-links", "admin@frionatural.cl")
    t.ok(pagina.locator("#top-auth-links a", has_text="Administración").count() == 1, "La cabecera del admin incluye Administración.")
    t.captura(pagina, "Destino del admin después de iniciar sesión")
    pagina.click("#link-cerrar-sesion")
    esperar_url(t, pagina, r"index\.html")
    login_ui(t, pagina, CUENTAS["ana"])
    esperar_url(t, pagina, r"index\.html")
    t.texto(pagina, "#top-auth-links", "Mis pedidos")
    t.ok(pagina.locator("#top-auth-links a", has_text="Mi cuenta").count() == 1, "La cabecera de ana incluye Mi cuenta.")
    t.captura(pagina, "Destino de ana después de iniciar sesión")
    logins = t.solicitudes("POST", r"^/auth/login$")
    t.ok([r["estado"] for r in logins] == [200, 200], f"S07 respondió {[r['estado'] for r in logins]} (se esperaba [200, 200]).")


def p02(t):
    pagina = t.pagina()
    login_ui(t, pagina, CUENTAS["ana"], "clave-mala")
    t.texto(pagina, "#error-login-general", "Correo o contraseña incorrectos.")
    t.ok(pagina.evaluate("sessionStorage.getItem('fn_sesion')") is None, "No queda sesión guardada en el navegador.")
    t.ok([r["estado"] for r in t.solicitudes("POST", r"^/auth/login$")] == [401], "S07 respondió 401.")
    t.captura(pagina, "Mensaje de credenciales incorrectas")


def p03(t):
    pagina = t.pagina("admin")
    pagina.goto(f"{WEB}/inventario.html")
    fila = fila_producto(pagina, 2)
    fila.wait_for()
    t.captura(pagina, "Inventario antes del cambio")
    fila.locator("input[type=number]").fill("37")
    fila.locator("input[type=checkbox]").uncheck()
    fila.get_by_role("button", name="Guardar").click()
    t.texto(pagina, "#aviso-inventario", "Se actualizó")
    pagina.reload()
    fila = fila_producto(pagina, 2)
    fila.wait_for()
    t.ok(fila.locator("input[type=number]").input_value() == "37" and not fila.locator("input[type=checkbox]").is_checked(),
         "Tras recargar, el producto 2 muestra stock 37 y no disponible.")
    t.captura(pagina, "Inventario después de recargar")
    doc = producto(2)
    t.datos("Producto 2 en fn_inventory.products después del cambio", doc)
    t.ok(doc["stock"] == 37 and doc["disponible"] is False, f"MongoDB: stock {doc['stock']}, disponible {doc['disponible']}.")
    t.ok([r["estado"] for r in t.solicitudes("PATCH", r"/products/2/availability")] == [200], "S05 respondió 200.")
    fila.locator("input[type=number]").fill("50")
    fila.locator("input[type=checkbox]").check()
    fila.get_by_role("button", name="Guardar").click()
    t.texto(pagina, "#aviso-inventario", "Se actualizó")
    t.anotar("Restauración: el producto 2 vuelve a stock 50 y disponible.")


def p04(t):
    pagina = t.pagina("admin")
    pagina.goto(f"{WEB}/inventario.html")
    pagina.locator("#form-producto").wait_for()
    pagina.fill("#producto-nombre", "Cono Menta")
    pagina.fill("#producto-categoria", "Conos Clásicos")
    pagina.fill("#producto-precio", "3900")
    pagina.fill("#producto-stock", "10")
    pagina.fill("#producto-descripcion", "Cono de menta artesanal")
    pagina.click("#boton-guardar-producto")
    t.texto(pagina, "#aviso-inventario", "Se agregó Cono Menta")
    nuevo = int(re.search(r"ID (\d+)", pagina.inner_text("#aviso-inventario")).group(1))
    t.captura(pagina, "Producto agregado")
    fila = fila_producto(pagina, nuevo)
    fila.get_by_role("button", name="Editar").click()
    pagina.fill("#producto-precio", "4100")
    pagina.click("#boton-guardar-producto")
    t.texto(pagina, "#aviso-inventario", "Se guardaron los cambios de Cono Menta")
    doc = producto(nuevo)
    t.datos(f"Producto {nuevo} en MongoDB después de editarlo", doc)
    t.ok(doc and doc["precio"] == 4100, f"MongoDB: el producto {nuevo} tiene precio 4100.")
    fila = fila_producto(pagina, nuevo)
    boton = fila.get_by_role("button", name="Eliminar")
    boton.click()
    fila.get_by_role("button", name="¿Confirmar?").click()
    t.texto(pagina, "#aviso-inventario", "Se eliminó Cono Menta")
    t.captura(pagina, "Producto eliminado")
    t.datos(f"Búsqueda del producto {nuevo} en MongoDB después de eliminarlo", {"encontrado": producto(nuevo)})
    t.ok(producto(nuevo) is None, f"MongoDB: el producto {nuevo} ya no existe.")
    estados = [(r["metodo"], r["estado"]) for r in t.solicitudes() if r["ruta"].startswith("/products") and r["metodo"] != "GET"]
    t.ok(estados == [("POST", 201), ("PUT", 200), ("DELETE", 204)], f"Respuestas de S03, S04 y S06: {estados}.")


def p05(t):
    pagina = t.pagina("dueno")
    pagina.goto(f"{WEB}/inventario.html")
    fila_producto(pagina, 1).wait_for()
    t.ok("d-none" in pagina.get_attribute("#seccion-producto", "class"), "La pantalla del dueño no muestra el formulario de productos.")
    antes = mongo.fn_inventory.products.count_documents({})
    estado = pagina.evaluate("""async () => { try { await llamarApi("POST", "/products", {nombre: "Prueba", categoria: "Conos",
        precio: 1000, stock: 1}); return 0; } catch (e) { return e.estado; } }""")
    t.ok(estado == 403, f"S03 forzado desde la consola respondió {estado}.")
    t.ok(mongo.fn_inventory.products.count_documents({}) == antes, f"MongoDB sigue con {antes} productos.")
    t.captura(pagina, "Inventario visto por el dueño")


def p06(t):
    pagina = t.pagina("admin")
    pagina.goto(f"{WEB}/inventario.html")
    fila = fila_producto(pagina, 3)
    fila.wait_for()
    antes = producto(3)["stock"]
    marca = len(t.red)
    fila.locator("input[type=number]").fill("-3")
    fila.get_by_role("button", name="Guardar").click()
    t.texto(pagina, "#aviso-inventario", "debe ser un número entero entre 0 y 100.000")
    t.ok(not t.solicitudes("PATCH", desde=marca), "No se envió ninguna solicitud S05.")
    t.ok(producto(3)["stock"] == antes, f"MongoDB: el stock del producto 3 sigue en {antes}.")
    t.captura(pagina, "Aviso de stock inválido")


def p07(t):
    pagina = t.pagina("admin")
    pagina.goto(f"{WEB}/inventario.html")
    fila_producto(pagina, 1).wait_for()
    compose("stop", "inventory")
    t.anotar("Se detuvo el contenedor inventory.")
    try:
        pagina.reload()
        t.texto(pagina, "#estado-inventario", "No se pudo cargar el inventario: Error al comunicarse con el servicio")
        t.ok("(ref. " in pagina.inner_text("#estado-inventario"), "El mensaje incluye la referencia de la solicitud.")
        t.ok([r["estado"] for r in t.solicitudes("GET", r"^/products$")][-1] == 502, "El gateway respondió 502.")
        t.captura(pagina, "Inventario con el servicio detenido")
    finally:
        compose("start", "inventory")
        esperar(servicio_listo, 60, "inventory no volvió a responder")
    t.anotar("Se volvió a iniciar inventory.")
    pagina.reload()
    fila_producto(pagina, 7).wait_for()
    t.ok(pagina.locator("#cuerpo-inventario tr").count() >= 7, "Al volver el servicio, la tabla muestra los productos.")
    t.captura(pagina, "Inventario recuperado")


def p08(t):
    pagina = t.pagina()
    pagina.goto(f"{WEB}/pedidos_online.html")
    pagina.locator("[data-producto]").first.wait_for()
    api = t.api("GET", "/products?available=true").json()
    vista = sorted(int(x) for x in pagina.eval_on_selector_all("[data-producto]", "els => els.map(e => e.dataset.producto)"))
    t.datos("Productos de S01 (available=true)", api)
    t.ok(vista == sorted(p["id"] for p in api), f"La carta muestra los productos {vista}, los mismos de S01.")
    nombres = pagina.eval_on_selector_all(".tarjeta-producto .nombre", "els => els.map(e => e.textContent)")
    t.ok(sorted(nombres) == sorted(p["nombre"] for p in api), "Los nombres de la carta coinciden con S01.")
    t.captura(pagina, "Carta con todos los productos disponibles")
    r = t.api("PATCH", "/products/6/availability", "admin", {"disponible": False})
    t.ok(r.status_code == 200, "El admin marcó el producto 6 como no disponible.")
    try:
        pagina.reload()
        pagina.locator("[data-producto]").first.wait_for()
        t.ok(pagina.locator("[data-producto='6']").count() == 0, "Tras recargar, el producto 6 ya no aparece en la carta.")
        t.captura(pagina, "Carta sin el producto 6")
        t.datos("Producto 6 en MongoDB", producto(6))
    finally:
        t.api("PATCH", "/products/6/availability", "admin", {"disponible": True})
    t.anotar("Restauración: el producto 6 vuelve a estar disponible.")


def p09(t):
    pagina = t.pagina("ana")
    pagina.goto(f"{WEB}/pedidos_online.html")
    pagina.locator("[data-producto='1']").wait_for()
    stock_antes = {i: producto(i)["stock"] for i in (1, 3)}
    pagina.click("[data-producto='1']")
    pagina.click("[data-producto='1']")
    pagina.click("[data-producto='3']")
    pagina.goto(f"{WEB}/carrito.html")
    pagina.locator(".fila-carrito").first.wait_for()
    for campo, valor in ENVIO.items():
        pagina.fill(f"#input-envio-{campo}", valor)
    t.captura(pagina, "Carrito con dos productos y datos de envío")
    pagina.click("#btn-pasar-pago")
    esperar_url(t, pagina, r"pago\.html\?pedido=PED-")
    id_pedido = pagina.url.split("pedido=")[1]
    pagina.locator("#form-pago:not(.d-none)").wait_for()
    t.captura(pagina, "Página de pago con el pedido creado")
    doc = mongo.fn_orders.orders.find_one({"id": id_pedido}, {"_id": 0})
    t.datos(f"Pedido {id_pedido} en fn_orders.orders", doc)
    t.ok(doc["estado"] == "PENDIENTE_PAGO" and doc["total"] == 12200, f"MongoDB: {id_pedido} en {doc['estado']} con total {doc['total']}.")
    stock = {i: producto(i)["stock"] for i in (1, 3)}
    t.datos("Stock de los productos 1 y 3 antes y después", {"antes": stock_antes, "despues": stock})
    t.ok(stock[1] == stock_antes[1] - 2 and stock[3] == stock_antes[3] - 1, f"El stock bajó de {stock_antes} a {stock}.")
    t.ok([r["estado"] for r in t.solicitudes("POST", r"^/orders$")] == [201], "S18 respondió 201.")
    t.ej.estado["pedido_ana"] = id_pedido


def p10(t):
    r = t.api("PATCH", "/products/5/availability", "admin", {"disponible": True, "stock": 3})
    if r.status_code != 200:
        raise Bloqueo(f"No se pudo preparar el stock del producto 5: {r.status_code}")
    t.anotar("Preparación: el admin dejó el producto 5 con stock 3.")
    try:
        pagina = t.pagina("ana")
        pagina.goto(f"{WEB}/index.html")
        pagina.evaluate("localStorage.setItem('fn_carrito', JSON.stringify([{id: 5, cantidad: 5}]))")
        pedidos_antes = mongo.fn_orders.orders.count_documents({})
        pagina.goto(f"{WEB}/carrito.html")
        pagina.locator(".fila-carrito").first.wait_for()
        for campo, valor in ENVIO.items():
            pagina.fill(f"#input-envio-{campo}", valor)
        pagina.click("#btn-pasar-pago")
        t.texto(pagina, "#aviso-carrito", "Producto 5 sin stock o no disponible")
        t.captura(pagina, "Rechazo por falta de stock")
        t.ok([r["estado"] for r in t.solicitudes("POST", r"^/orders$")] == [409], "S18 respondió 409.")
        t.ok(mongo.fn_orders.orders.count_documents({}) == pedidos_antes, "No se creó ningún pedido.")
        t.datos("Producto 5 en MongoDB después del rechazo", producto(5))
        t.ok(producto(5)["stock"] == 3, "El stock del producto 5 sigue en 3.")
        pagina.evaluate("localStorage.removeItem('fn_carrito')")
    finally:
        t.api("PATCH", "/products/5/availability", "admin", {"disponible": True, "stock": 50})
    t.anotar("Restauración: el producto 5 vuelve a stock 50 y el carrito queda vacío.")


def p33(t):
    pagina = t.pagina("ana")
    pagina.goto(f"{WEB}/index.html")
    pagina.evaluate("localStorage.setItem('fn_carrito', JSON.stringify([{id: 1, cantidad: 1}]))")
    pagina.goto(f"{WEB}/carrito.html")
    cantidad = pagina.locator(".fila-carrito input[type=number]").first
    cantidad.wait_for()
    marca = len(t.red)
    cantidad.fill("60")
    cantidad.dispatch_event("change")
    t.texto(pagina, "#aviso-flotante", "Puedes pedir hasta 50 unidades de un producto.")
    carrito = pagina.evaluate("JSON.parse(localStorage.getItem('fn_carrito'))")
    t.datos("Carrito guardado en el navegador", carrito)
    t.ok(carrito == [{"id": 1, "cantidad": 50}], f"El carrito quedó con {carrito}.")
    t.ok(pagina.locator(".fila-carrito input[type=number]").first.input_value() == "50", "La cantidad en pantalla quedó en 50.")
    t.ok(not t.solicitudes(desde=marca), "No se envió ninguna solicitud al servidor.")
    t.captura(pagina, "Cantidad limitada a 50")
    pagina.evaluate("localStorage.removeItem('fn_carrito')")


def p11(t):
    id_pedido = t.ej.estado.get("pedido_ana")
    if not id_pedido:
        raise Bloqueo("Falta el pedido creado en P09")
    pagina = t.pagina("ana")
    pagina.goto(f"{WEB}/pago.html?pedido={id_pedido}")
    pagina.locator("#form-pago:not(.d-none)").wait_for()
    pagina.check("#pago-webpay")
    pagina.click("#btn-confirmar-pago")
    pagina.locator("#estado-pago[data-referencia]").wait_for()
    referencia = pagina.get_attribute("#estado-pago", "data-referencia")
    t.texto(pagina, "#estado-pago", "Esperando la confirmación del proveedor")
    t.captura(pagina, "Pago iniciado, esperando al proveedor")
    monto = mongo.fn_orders.orders.find_one({"id": id_pedido})["total"]
    event_id, cuerpo, r = aviso_proveedor(t, referencia, monto)
    t.datos("Aviso firmado del proveedor de prueba y su respuesta", {"cuerpo": json.loads(cuerpo), "estado": r.status_code, "respuesta": r.json()})
    t.ok(r.status_code == 200 and r.json().get("procesado") is True, "S28 procesó el aviso APROBADO.")
    t.texto(pagina, "#estado-pago", f"Pago aprobado. Tu pedido {id_pedido} quedó pagado.", segundos=20)
    t.captura(pagina, "Pago aprobado en la pantalla")
    pago = mongo.fn_payments.payments.find_one({"order_id": id_pedido}, {"_id": 0})
    pedido = mongo.fn_orders.orders.find_one({"id": id_pedido}, {"_id": 0, "id": 1, "estado": 1, "historial": 1})
    t.datos("Pago y pedido en MongoDB después del aviso", {"pago": pago, "pedido": pedido})
    t.ok(pago["estado"] == "APROBADO" and pedido["estado"] == "PAGADO", f"MongoDB: pago {pago['estado']}, pedido {pedido['estado']}.")
    t.ok([r["estado"] for r in t.solicitudes("POST", r"^/payments$")] == [201], "S26 respondió 201.")
    t.ej.estado["aviso"] = (cuerpo, id_pedido)


def p12(t):
    if "aviso" not in t.ej.estado:
        raise Bloqueo("Falta el aviso de pago de P11")
    cuerpo, id_pedido = t.ej.estado["aviso"]
    r = t.api("POST", "/payments/webhook", contenido=cuerpo,
              cabeceras={"Content-Type": "application/json", "X-Provider-Signature": firmar_aviso(cuerpo)})
    t.datos("Reenvío del mismo aviso y su respuesta", {"estado": r.status_code, "respuesta": r.json()})
    t.ok(r.status_code == 200 and r.json() == {"procesado": False, "duplicado": True}, f"S28 respondió {r.json()}.")
    pagos = list(mongo.fn_payments.payments.find({"order_id": id_pedido}, {"_id": 0}))
    historial = mongo.fn_orders.orders.find_one({"id": id_pedido})["historial"]
    pagados = [h for h in historial if h["estado"] == "PAGADO"]
    t.datos("Pagos e historial del pedido después del reenvío", {"pagos": pagos, "historial": historial})
    t.ok(len(pagos) == 1 and len(pagados) == 1, f"Hay {len(pagos)} pago y {len(pagados)} paso a PAGADO.")


def abrir_detalle(t, pagina, id_pedido):
    pagina.goto(f"{WEB}/mis_pedidos.html")
    fila = pagina.locator(f"tr[data-pedido='{id_pedido}']")
    fila.wait_for()
    fila.get_by_role("button", name="Ver detalle").click()
    pagina.locator(f"#detalle-pedido[data-pedido='{id_pedido}'] table").wait_for()


def p13(t):
    id_pedido = t.ej.estado.get("pedido_ana")
    if not id_pedido:
        raise Bloqueo("Falta el pedido de P09")
    pagina = t.pagina("ana")
    abrir_detalle(t, pagina, id_pedido)
    detalle = pagina.inner_text("#cuerpo-detalle")
    s20 = t.api("GET", f"/orders/{id_pedido}", "ana").json()
    t.datos(f"S20 del pedido {id_pedido} (lectura autorizada posterior)", s20)
    t.ok(s20["estado"] in detalle and "$12.200" in detalle, f"El detalle muestra el estado {s20['estado']} y el total $12.200.")
    t.ok("Webpay $12.200 (APROBADO)" in detalle, "El detalle muestra el pago Webpay APROBADO (payments).")
    t.ok("Conos Clásicos" in detalle and "Especialidades" in detalle, "El detalle muestra la categoría de cada producto (inventory).")
    t.ok(pagina.locator("#aviso-detalle-incompleto").count() == 0, "El detalle no tiene avisos de información incompleta.")
    t.ok(any(r["ruta"] == "/graphql" and r["estado"] == 200 for r in t.solicitudes()), "Las consultas GraphQL respondieron 200.")
    t.captura(pagina, "Detalle del pedido en Mis pedidos")


def p14(t):
    id_pedido = t.ej.estado.get("pedido_ana")
    if not id_pedido:
        raise Bloqueo("Falta el pedido de P09")
    pagina = t.pagina("pedro")
    pagina.goto(f"{WEB}/mis_pedidos.html")
    pagina.wait_for_load_state("networkidle")
    t.ok(pagina.locator(f"tr[data-pedido='{id_pedido}']").count() == 0, "La lista de pedro no incluye el pedido de ana.")
    pagina.evaluate(f"verDetalle('{id_pedido}')")
    t.texto(pagina, "#cuerpo-detalle .alert-danger", "No se pudo cargar el pedido")
    detalle = pagina.inner_text("#cuerpo-detalle")
    t.ok("Webpay" not in detalle and ENVIO["direccion"] not in detalle, "El detalle no revela pagos ni envío del pedido ajeno.")
    r = t.api("GET", f"/orders/{id_pedido}", "pedro")
    t.datos("S20 del pedido de ana pedido por pedro", {"estado": r.status_code, "respuesta": r.json()})
    t.ok(r.status_code == 404, f"S20 directo respondió {r.status_code}.")
    t.captura(pagina, "Intento de ver un pedido ajeno")


def p15(t):
    id_pedido = t.ej.estado.get("pedido_ana")
    if not id_pedido:
        raise Bloqueo("Falta el pedido de P09")
    pagina = t.pagina("ana")
    compose("stop", "inventory")
    t.anotar("Se detuvo el contenedor inventory.")
    try:
        abrir_detalle(t, pagina, id_pedido)
        t.texto(pagina, "#aviso-detalle-incompleto", "Parte de la información no está disponible")
        detalle = pagina.inner_text("#cuerpo-detalle")
        t.ok("No disponible" in detalle and "Webpay" in detalle, "Los productos aparecen como No disponible; el pago sí aparece.")
        respuestas = [r for r in t.red if r["ruta"] == "/graphql"]
        t.ok("SERVICE_UNAVAILABLE" in respuestas[-1]["_respuesta"].text(), "La respuesta GraphQL trae errors con SERVICE_UNAVAILABLE.")
        t.captura(pagina, "Detalle incompleto con inventory detenido")
    finally:
        compose("start", "inventory")
        esperar(servicio_listo, 60, "inventory no volvió a responder")
    t.anotar("Se volvió a iniciar inventory.")
    abrir_detalle(t, pagina, id_pedido)
    pagina.wait_for_load_state("networkidle")
    t.ok(pagina.locator("#aviso-detalle-incompleto").count() == 0 and "Conos Clásicos" in pagina.inner_text("#cuerpo-detalle"),
         "Con inventory de vuelta, el detalle sale completo y sin aviso.")
    t.captura(pagina, "Detalle completo tras la recuperación")


def p16(t):
    pagina = t.pagina("ana")
    pagina.goto(f"{WEB}/mis_pedidos.html")
    pagina.wait_for_load_state("networkidle")
    respuesta = pagina.evaluate("""async () => {
        try {
            const r = await consultarGraphql('{ pedidos { pedidos { items { producto { id { x } } } } } }');
            return {estado: 200, errores: (r.errors || []).map((e) => e.message), datos: r.data ?? null};
        } catch (e) { return {estado: e.estado, errores: [e.message], datos: null}; }
    }""")
    t.datos("Respuesta de la consulta demasiado profunda", respuesta)
    t.ok(any("Consulta demasiado profunda (máximo 5)" in m for m in respuesta["errores"]) and not respuesta["datos"],
         f"GraphQL rechazó la consulta (HTTP {respuesta['estado']}): {respuesta['errores']}.")


def nuevo_pedido_ana(t, items):
    r = t.api("POST", "/orders", "ana", {"items": items, "envio": ENVIO})
    if r.status_code != 201:
        raise Bloqueo(f"No se pudo preparar el pedido: {r.status_code} {r.text}")
    return r.json()["id"]


def p17(t):
    stock_antes = producto(4)["stock"]
    id_pedido = nuevo_pedido_ana(t, [{"product_id": 4, "cantidad": 2}])
    t.anotar(f"Preparación: ana tiene el pedido {id_pedido} PENDIENTE_PAGO (stock del producto 4 bajó a {producto(4)['stock']}).")
    pagina = t.pagina("ana")
    abrir_detalle(t, pagina, id_pedido)
    pagina.fill("#input-motivo-anulacion", "Me equivoqué de sabor")
    pagina.click("#form-anular button[type=submit]")
    t.texto(pagina, "#aviso-accion-pedido", f"El pedido {id_pedido} quedó anulado.")
    t.captura(pagina, "Pedido anulado")
    doc = mongo.fn_orders.orders.find_one({"id": id_pedido}, {"_id": 0, "estado": 1, "motivo_anulacion": 1})
    t.datos("Pedido y stock después de anular", {"pedido": doc, "stock_producto_4": producto(4)["stock"], "stock_antes": stock_antes})
    t.ok(doc["estado"] == "ANULADO" and doc["motivo_anulacion"] == "Me equivoqué de sabor", "MongoDB: el pedido quedó ANULADO con su motivo.")
    esperar(lambda: producto(4)["stock"] == stock_antes, 10, "El stock del producto 4 no volvió")
    t.ok(producto(4)["stock"] == stock_antes, f"El stock del producto 4 volvió a {stock_antes}.")


def p18(t):
    id_pedido = nuevo_pedido_ana(t, [{"product_id": 4, "cantidad": 1}])
    pagina = t.pagina("ana")
    abrir_detalle(t, pagina, id_pedido)
    marca = len(t.red)
    pagina.fill("#input-motivo-anulacion", "no")
    pagina.click("#form-anular button[type=submit]")
    t.texto(pagina, "#aviso-accion-pedido", "Escribe un motivo de al menos 5 caracteres.")
    t.ok(not t.solicitudes("POST", r"/cancel$", desde=marca), "No se envió S21.")
    t.ok(mongo.fn_orders.orders.find_one({"id": id_pedido})["estado"] == "PENDIENTE_PAGO", "El pedido sigue PENDIENTE_PAGO.")
    t.captura(pagina, "Rechazo del motivo corto")


def llenar_registro(pagina, correo, run):
    campos = {"#input-nombre": "Camila Rojas", "#input-run": run, "#input-direccion": "Calle 1", "#input-comuna": "Maipú",
              "#input-region": "Metropolitana", "#input-provincia": "Santiago", "#input-nacimiento": "2000-01-15",
              "#input-correo": correo, "#input-telefono": "+56 9 8765 4321", "#input-clave": "secreta123", "#input-clave2": "secreta123"}
    for selector, valor in campos.items():
        pagina.fill(selector, valor)
    pagina.select_option("#input-sexo", "Femenino")


def codigo_de(correo):
    doc = mongo.fn_clients.outbox.find_one({"para": correo}, sort=[("_id", -1)])
    return re.search(r"verificar tu cuenta: (\S+)", doc["cuerpo"]).group(1) if doc else None


def p19(t):
    correo = f"camila.{t.ej.sufijo}.{t.ej.viewport}@correo.cl"
    pagina = t.pagina()
    pagina.goto(f"{WEB}/registrarse.html")
    llenar_registro(pagina, correo, rut_valido(int(time.time()) % 20_000_000 + 5_000_000))
    pagina.click("#form-registro button[type=submit]")
    esperar_url(t, pagina, r"verificar_correo\.html")
    t.texto(pagina, "#aviso-verificacion", correo)
    esperar(lambda: codigo_de(correo), 10, "No llegó el código a la bandeja de prueba")
    codigo = codigo_de(correo)
    t.anotar("Se leyó el código de verificación desde la bandeja de prueba fn_clients.outbox (doble de prueba del correo).")
    pagina.fill("#input-codigo", codigo)
    pagina.click("#form-verificacion button[type=submit]")
    t.texto(pagina, "#aviso-verificacion", "Tu correo quedó verificado.")
    t.captura(pagina, "Correo verificado")
    login_ui(t, pagina, correo, "secreta123")
    esperar_url(t, pagina, r"index\.html")
    t.texto(pagina, "#top-auth-links", correo)
    usuario = mongo.fn_auth.users.find_one({"email": correo}, {"_id": 0, "password_hash": 0})
    cliente = mongo.fn_clients.clients.find_one({"correo": correo}, {"_id": 0, "verify_hash": 0})
    t.datos("Usuario y cliente creados", {"usuario": usuario, "cliente": cliente})
    t.ok(usuario["email_verificado"] and cliente["email_verificado"], "MongoDB: la cuenta quedó verificada en auth y clients.")
    estados = [(r["ruta"], r["estado"]) for r in t.solicitudes("POST")]
    t.ok(estados == [("/clients", 201), ("/clients/verify-email", 200), ("/auth/login", 200)], f"Respuestas: {estados}.")
    t.captura(pagina, "Sesión iniciada con la cuenta nueva")


def p20(t):
    pagina = t.pagina()
    pagina.goto(f"{WEB}/registrarse.html")
    llenar_registro(pagina, f"rut.{t.ej.sufijo}@correo.cl", "12.345.678-9")
    pagina.click("#form-registro button[type=submit]")
    t.texto(pagina, "#error-run", "RUT inválido. Formato: 12.345.678-5.")
    t.ok(not t.solicitudes("POST", r"^/clients$"), "No se envió S09 con el RUT inválido.")
    t.captura(pagina, "RUT inválido rechazado")
    correo = f"sinverificar.{t.ej.sufijo}.{t.ej.viewport}@correo.cl"
    pagina.goto(f"{WEB}/registrarse.html")
    llenar_registro(pagina, correo, rut_valido(int(time.time()) % 20_000_000 + 30_000_000))
    pagina.click("#form-registro button[type=submit]")
    esperar_url(t, pagina, r"verificar_correo\.html")
    pagina.fill("#input-codigo", "codigo-que-no-existe")
    pagina.click("#form-verificacion button[type=submit]")
    t.texto(pagina, "#aviso-verificacion", "El código no es válido o ya se usó.")
    t.captura(pagina, "Código inválido rechazado")
    login_ui(t, pagina, correo, "secreta123")
    t.texto(pagina, "#error-login-general", "Debes verificar tu correo antes de iniciar sesión")
    t.captura(pagina, "Inicio de sesión sin verificar rechazado")
    estados = [(r["ruta"], r["estado"]) for r in t.solicitudes("POST")]
    t.ok(("/clients/verify-email", 400) in estados and ("/auth/login", 403) in estados, f"Respuestas: {estados}.")
    t.ok(not mongo.fn_auth.users.find_one({"email": correo})["email_verificado"], "MongoDB: la cuenta sigue sin verificar.")


def p21(t):
    pagina = t.pagina("ana")
    pagina.goto(f"{WEB}/mi_cuenta.html")
    pagina.locator("#form-cuenta:not(.d-none)").wait_for()
    pagina.fill("#cuenta-telefono", "+56 9 1111 2222")
    pagina.click("#form-cuenta button[type=submit]")
    t.texto(pagina, "#aviso-cuenta", "Tus datos quedaron guardados.")
    t.captura(pagina, "Datos guardados")
    pagina.click("#link-cerrar-sesion")
    t.ej.olvidar("ana")
    esperar_url(t, pagina, r"index\.html")
    login_ui(t, pagina, CUENTAS["ana"])
    esperar_url(t, pagina, r"index\.html")
    pagina.goto(f"{WEB}/mi_cuenta.html")
    pagina.locator("#form-cuenta:not(.d-none)").wait_for()
    t.ok(pagina.input_value("#cuenta-telefono") == "+56 9 1111 2222", "En la nueva sesión el teléfono sigue cambiado.")
    t.captura(pagina, "Mi cuenta en una nueva sesión")
    doc = mongo.fn_clients.clients.find_one({"correo": CUENTAS["ana"]}, {"_id": 0, "telefono": 1, "user_id": 1})
    t.datos("Cliente ana en fn_clients.clients", doc)
    t.ok(doc["telefono"] == "+56 9 1111 2222", "MongoDB tiene el teléfono nuevo.")


def p22(t):
    pagina = t.pagina()
    pagina.goto(f"{WEB}/mi_cuenta.html")
    t.texto(pagina, "#aviso-cuenta", "Para ver esta página debes iniciar sesión.")
    t.ok(not t.solicitudes("GET", r"/clients/me"), "No se llamó a S11 sin sesión.")
    t.captura(pagina, "Mi cuenta sin sesión")
    login_ui(t, pagina, CUENTAS["ana"])
    esperar_url(t, pagina, r"index\.html")
    pagina.goto(f"{WEB}/mi_cuenta.html")
    pagina.locator("#form-cuenta:not(.d-none)").wait_for()
    borradas = mongo.fn_auth.sessions.delete_many({"user_id": "CLI-ANA"}).deleted_count
    t.ej.olvidar("ana")
    t.anotar(f"Se revocaron en el servidor las {borradas} sesiones de ana (fn_auth.sessions).")
    pagina.fill("#cuenta-comuna", "Maipú")
    pagina.click("#form-cuenta button[type=submit]")
    esperar_url(t, pagina, r"iniciar_sesion\.html\?expirada=1")
    t.texto(pagina, "#error-login-general", "Tu sesión expiró. Inicia sesión de nuevo.")
    t.ok([r["estado"] for r in t.solicitudes("PUT", r"/clients/me")] == [401], "S12 con la sesión revocada respondió 401.")
    t.captura(pagina, "Vuelta al login con la sesión revocada")


def p23(t):
    pagina = t.pagina()
    pagina.goto(f"{WEB}/contacto.html")
    pagina.fill("#input-contacto-nombre", "Camila")
    pagina.fill("#input-contacto-correo", "camila-sin-arroba")
    pagina.fill("#input-contacto-asunto", "Horarios")
    pagina.fill("#input-contacto-mensaje", "¿Abren los domingos?")
    pagina.click("#form-contacto button[type=submit]")
    t.texto(pagina, "#confirmacion-contacto", "Completa todos los campos con un correo válido.")
    t.ok(not t.solicitudes("POST", r"/contact"), "No se envió S17 con el correo inválido.")
    correo = f"contacto.{t.ej.sufijo}@correo.cl"
    pagina.fill("#input-contacto-correo", correo)
    pagina.click("#form-contacto button[type=submit]")
    t.texto(pagina, "#confirmacion-contacto", "¡Gracias Camila! Recibimos tu mensaje")
    t.captura(pagina, "Confirmación del contacto")
    doc = mongo.fn_clients.contact_messages.find_one({"correo": correo}, {"_id": 0})
    t.datos("Mensaje en fn_clients.contact_messages", doc)
    t.ok(doc and doc["asunto"] == "Horarios", "MongoDB guardó el mensaje.")
    t.ok([r["estado"] for r in t.solicitudes("POST", r"/contact")] == [201], "S17 respondió 201.")


def p24(t):
    pagina = t.pagina("admin")
    pagina.goto(f"{WEB}/administracion.html")
    fila = pagina.locator("tr[data-cliente='CLI-PEDRO']")
    fila.wait_for()
    fila.get_by_role("button", name="Editar").click()
    pagina.fill("#cliente-comuna", "Ñuñoa")
    pagina.click("#form-cliente button[type=submit]")
    t.texto(pagina, "#aviso-clientes", "Se guardaron los datos de")
    t.ok(mongo.fn_clients.clients.find_one({"user_id": "CLI-PEDRO"})["comuna"] == "Ñuñoa", "MongoDB: la comuna de pedro es Ñuñoa.")
    fila = pagina.locator("tr[data-cliente='CLI-PEDRO']")
    fila.get_by_role("button", name="Dar de baja").click()
    fila.get_by_role("button", name="¿Confirmar?").click()
    t.texto(pagina, "#aviso-clientes", "Se dio de baja a")
    pagina.locator("tr[data-cliente='CLI-PEDRO'] td:nth-child(6)", has_text="No").wait_for()
    t.anotar("La fila de pedro muestra Activo: No.")
    t.captura(pagina, "Cliente editado y dado de baja")
    t.datos("Pedro en clients y users", {"cliente": mongo.fn_clients.clients.find_one({"user_id": "CLI-PEDRO"}, {"_id": 0}),
                                          "usuario": mongo.fn_auth.users.find_one({"user_id": "CLI-PEDRO"}, {"_id": 0, "password_hash": 0})})
    t.ej.olvidar("pedro")
    otra = t.pagina()
    login_ui(t, otra, CUENTAS["pedro"])
    t.texto(otra, "#error-login-general", "Cuenta deshabilitada")
    t.captura(otra, "Inicio de sesión de la cuenta dada de baja")
    estados = [(r["metodo"], r["estado"]) for r in t.solicitudes() if r["ruta"].startswith("/clients/CLI-PEDRO") or r["ruta"] == "/auth/login"]
    t.ok(estados == [("PUT", 200), ("DELETE", 204), ("POST", 403)], f"Respuestas: {estados}.")


def p25(t):
    correo = f"cajero2.{t.ej.sufijo}.{t.ej.viewport}@frionatural.cl"
    pagina = t.pagina("admin")
    pagina.goto(f"{WEB}/administracion.html")
    pagina.locator("#cuerpo-usuarios tr").first.wait_for()
    pagina.fill("#usuario-email", correo)
    pagina.fill("#usuario-clave", CLAVE)
    pagina.select_option("#usuario-rol", "cajero")
    pagina.click("#form-usuario button[type=submit]")
    t.texto(pagina, "#aviso-usuarios", f"Se creó {correo}")
    fila = pagina.locator("#cuerpo-usuarios tr", has_text=correo)
    fila.wait_for()
    fila.locator("select").select_option("despacho")
    fila.get_by_role("button", name="Guardar").click()
    t.texto(pagina, "#aviso-usuarios", "quedó con el perfil despacho")
    t.captura(pagina, "Usuario creado y con perfil cambiado")
    doc = mongo.fn_auth.users.find_one({"email": correo}, {"_id": 0, "password_hash": 0})
    t.datos("Usuario en fn_auth.users", doc)
    t.ok(doc["roles"] == ["despacho"], f"MongoDB: el usuario tiene el perfil {doc['roles']}.")
    otra = t.pagina()
    login_ui(t, otra, correo)
    esperar_url(t, otra, r"despacho\.html")
    t.ok(otra.locator("#top-auth-links a", has_text="Despacho").count() == 1 and otra.locator("#top-auth-links a", has_text="Cajero").count() == 0,
         "La cuenta ve el enlace Despacho y no el de Cajero.")
    t.captura(otra, "La cuenta nueva entra con el perfil despacho")


def p26(t):
    pagina = t.pagina("ana")
    pagina.goto(f"{WEB}/administracion.html")
    t.texto(pagina, "#aviso-administracion", "Tu cuenta no tiene permiso para ver esta página.")
    estado = pagina.evaluate("async () => { try { await llamarApi('GET', '/admin/users'); return 0; } catch (e) { return e.estado; } }")
    t.ok(estado == 403, f"S29 forzado desde la consola respondió {estado}.")
    t.captura(pagina, "Administración vista por un cliente")


def p27(t):
    pagina = t.pagina("despacho")
    pagina.goto(f"{WEB}/despacho.html")
    t.texto(pagina, "#indicador-vivo", "En vivo", segundos=20)
    inicio = time.time()
    pedido = pedido_pagado_por_api(t, [{"product_id": 2, "cantidad": 1}])
    t.anotar(f"Preparación: ana pagó el pedido {pedido['id']} (pedido y aviso por la API).")
    pagina.locator("#eventos-despacho li", has_text=f"{pedido['id']} → PAGADO").wait_for(timeout=10000)
    demora = round(time.time() - inicio, 2)
    t.ok(demora < 5, f"El evento PAGADO de {pedido['id']} apareció en el panel en {demora} s.")
    fila = pagina.locator(f"tr[data-pedido='{pedido['id']}']")
    fila.wait_for()
    t.captura(pagina, "Pedido recibido en vivo en el panel de despacho")
    fila.get_by_role("button", name="Pasar a EN_PREPARACION").click()
    t.texto(pagina, "#aviso-despacho", f"El pedido {pedido['id']} pasó a EN_PREPARACION.")
    doc = mongo.fn_orders.orders.find_one({"id": pedido["id"]}, {"_id": 0, "estado": 1, "historial": 1})
    t.datos("Pedido en MongoDB después de avanzar", doc)
    t.ok(doc["estado"] == "EN_PREPARACION", "MongoDB: el pedido quedó EN_PREPARACION.")
    t.captura(pagina, "Pedido en preparación")


def p28(t):
    pagina = t.pagina("despacho")
    pagina.goto(f"{WEB}/despacho.html")
    t.texto(pagina, "#indicador-vivo", "En vivo", segundos=20)
    compose("restart", "orders")
    t.anotar("Se reinició el contenedor orders.")
    esperar(lambda: t.api("GET", "/orders?limit=1", "despacho").status_code == 200, 60, "orders no volvió a responder")
    t.texto(pagina, "#indicador-vivo", "En vivo", segundos=30)
    pedido = pedido_pagado_por_api(t, [{"product_id": 7, "cantidad": 1}])
    pagina.locator("#eventos-despacho li", has_text=f"{pedido['id']} → PAGADO").wait_for(timeout=30000)
    t.anotar(f"El evento del pedido {pedido['id']} llegó sin recargar la página.")
    t.captura(pagina, "Panel reconectado y recibiendo eventos")


def p29(t):
    id_pedido = t.ej.estado.get("pedido_ana")
    if not id_pedido or mongo.fn_orders.orders.find_one({"id": id_pedido})["estado"] != "PAGADO":
        raise Bloqueo("Falta el pedido pagado de P11")
    pagina = t.pagina("cajero")
    pagina.goto(f"{WEB}/cajero.html")
    fila = pagina.locator(f"tr[data-pedido='{id_pedido}']")
    fila.wait_for()
    fila.get_by_role("button", name="Emitir boleta").click()
    t.texto(pagina, "#aviso-cajero", f"del pedido {id_pedido}")
    numero = int(re.search(r"Boleta N° (\d+)", pagina.inner_text("#aviso-cajero")).group(1))
    t.captura(pagina, "Boleta emitida")
    fila.get_by_role("button", name="Emitir boleta").click()
    pagina.wait_for_load_state("networkidle")
    segunda = int(re.search(r"Boleta N° (\d+)", pagina.inner_text("#aviso-cajero")).group(1))
    t.ok(segunda == numero, f"La segunda emisión devolvió la misma boleta N° {segunda}.")
    boletas = list(mongo.fn_orders.receipts.find({"order_id": id_pedido}, {"_id": 0}))
    t.datos("Boletas del pedido en fn_orders.receipts", boletas)
    b = boletas[0]
    t.ok(len(boletas) == 1 and b["neto"] + b["iva"] == b["total"], f"MongoDB: una boleta con neto {b['neto']} + IVA {b['iva']} = {b['total']}.")
    cliente = t.pagina("ana")
    abrir_detalle(t, cliente, id_pedido)
    cliente.get_by_role("button", name="Ver boleta").click()
    t.texto(cliente, "#aviso-accion-pedido", f"Boleta N° {numero}")
    t.captura(cliente, "Ana ve la boleta en Mis pedidos")


def p30(t):
    time.sleep(6)
    pagina = t.pagina("dueno")
    pagina.goto(f"{WEB}/reporte.html")
    pagina.locator("#resultado-reporte:not(.d-none)").wait_for()
    total_pantalla = int(re.sub(r"\D", "", pagina.inner_text("#reporte-total")))
    inicio_mes = datetime.now().astimezone().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    vendidos = list(mongo.fn_orders.orders.find({"estado": {"$in": ["PAGADO", "EN_PREPARACION", "DESPACHADO", "ENTREGADO"]},
                                                 "creado": {"$gte": inicio_mes.astimezone(timezone.utc)}}, {"_id": 0, "id": 1, "total": 1}))
    total_bd = sum(p["total"] for p in vendidos)
    t.datos("Pedidos vendidos del mes en fn_orders.orders", {"pedidos": vendidos, "suma": total_bd, "pantalla": total_pantalla})
    t.ok(total_pantalla == total_bd, f"El total del reporte ({total_pantalla}) coincide con la suma en MongoDB ({total_bd}).")
    t.texto(pagina, "#reporte-frescura", "Datos procesados hasta el evento")
    t.captura(pagina, "Reporte del dueño")
    otra = t.pagina("cajero")
    otra.goto(f"{WEB}/reporte.html")
    t.texto(otra, "#aviso-reporte", "Tu cuenta no tiene permiso para ver esta página.")
    estado = otra.evaluate("async () => { try { await llamarApi('GET', '/reports/sales?desde=2026-11-01&hasta=2026-11-30'); return 0; } catch (e) { return e.estado; } }")
    t.ok(estado == 403, f"S25 pedido por el cajero respondió {estado}.")
    t.captura(otra, "Reporte visto por el cajero")


def p32(t):
    pagina = t.pagina()
    pagina.goto(f"{WEB}/iniciar_sesion.html")
    for _ in range(25):
        pagina.fill("#input-login-correo", CUENTAS["ana"])
        pagina.fill("#input-login-clave", "clave-mala")
        pagina.click("#form-login button[type=submit]")
        pagina.wait_for_timeout(150)
        if "Demasiadas solicitudes" in pagina.inner_text("#error-login-general"):
            break
    t.texto(pagina, "#error-login-general", "Demasiadas solicitudes, intenta en un minuto")
    estados = [r["estado"] for r in t.solicitudes("POST", r"^/auth/login$")]
    t.anotar(f"Respuestas de S07: {estados.count(401)} veces 401 y {estados.count(429)} veces 429.")
    t.ok(429 in estados, "El gateway respondió 429 al superar el límite.")
    t.captura(pagina, "Límite de intentos de inicio de sesión")


FUNCIONES = {nombre.upper(): funcion for nombre, funcion in globals().items() if re.fullmatch(r"p\d\d", nombre)}


def reiniciar_entorno():
    entorno = {**os.environ, "GATEWAY_RATE_LIMIT": LIMITE_GENERAL}
    compose("down", "-v")
    salida = compose("up", "-d", "--build", env=entorno)
    if salida.returncode != 0:
        raise SystemExit(f"No se pudo levantar el entorno:\n{salida.stderr}")
    esperar(gateway_listo, 120, "El gateway no respondió")
    esperar(servicio_listo, 120, "inventory no respondió")
    esperar(lambda: httpx.get(f"{WEB}/index.html", timeout=2).status_code == 200, 60, "El frontend no respondió")


def escribir_registro(ej, contexto):
    datos = {**contexto, "resultados": ej.resultados}
    (ej.carpeta / "registro.json").write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    conteo = {estado: sum(1 for r in ej.resultados if r["estado"] == estado) for estado in ("Aprobada", "Fallida", "Bloqueada", "No ejecutada")}
    lineas = [
        f"# Registro de la ejecución {ej.id}",
        "",
        "| Campo | Valor |",
        "|---|---|",
        *[f"| {clave} | {valor} |" for clave, valor in contexto.items()],
        "",
        "Resultado: " + ", ".join(f"{n} {e.lower()}{'s' if n != 1 else ''}" for e, n in conteo.items()) + ".",
        "",
    ]
    for r in ej.resultados:
        lineas += [
            f"## {r['prueba']} ({r['criterio']}): {r['estado']}",
            "",
            f"- **Inicio:** {r['inicio']} · **Duración:** {r['duracion_s']} s",
            f"- **Resultado esperado:** {' '.join(r['esperado'])}",
            "- **Resultado observado:**",
            *[f"  - {o}" for o in r["observado"]],
        ]
        if r["motivo"]:
            lineas.append(f"- **Motivo del estado:** {r['motivo']}")
        lineas.append(f"- **Identificadores de correlación del frontend:** {', '.join(r['cids_frontend']) or '—'}")
        lineas.append("- **Evidencias:**")
        lineas += [f"  - {e['id']}: {e['descripcion']} (`{e['archivo']}`)" for e in r["evidencias"]]
        lineas.append("")
    (ej.carpeta / "REGISTRO.md").write_text("\n".join(lineas), encoding="utf-8")
    return conteo


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("run")
    parser.add_argument("--viewport", choices=VIEWPORTS, default="escritorio")
    parser.add_argument("--solo-criticas", action="store_true")
    parser.add_argument("--pruebas", default="")
    parser.add_argument("--sin-reiniciar", action="store_true")
    parser.add_argument("--ejecutor", default="Benjamín (script lanzado en su equipo)")
    args = parser.parse_args()

    elegidas = [p for p in PRUEBAS if p["id"] in FUNCIONES]
    if args.solo_criticas:
        elegidas = [p for p in elegidas if p["id"] in CRITICAS]
    if args.pruebas:
        pedidas = args.pruebas.split(",")
        elegidas = [p for p in elegidas if p["id"] in pedidas]

    sucio = bool(subprocess.run(["git", "status", "--porcelain", "--", "backend", "frontend", "tests", "docker-compose.yml", "Dockerfile"],
                                cwd=RAIZ, capture_output=True, text=True).stdout.strip())
    if not args.sin_reiniciar:
        print("Restaurando el estado inicial (docker compose down -v y up)…")
        reiniciar_entorno()

    with sync_playwright() as p:
        navegador = p.chromium.launch(channel="chrome")
        ej = Ejecucion(args, navegador)
        vp = VIEWPORTS[args.viewport]["viewport"]
        contexto = {
            "Ejecución": ej.id,
            "Fecha y hora de inicio": ahora_iso(),
            "Ejecutor": args.ejecutor,
            "Versión": VERSION + (" con cambios sin registrar" if sucio else ""),
            "Protocolo": VERSION_PROTOCOLO,
            "Entorno": f"Docker Compose local, {platform.system()} {platform.release()}; límite general del gateway {LIMITE_GENERAL}/min (el de inicio de sesión se mantiene en 20/min)",
            "Estado inicial": "Restaurado con docker compose down -v y up (datos de seed.py)" if not args.sin_reiniciar else "Sin restaurar",
            "Navegador": f"Google Chrome {navegador.version} controlado por Playwright",
            "Viewport": f"{args.viewport} {vp['width']} x {vp['height']}" + (" (emulación móvil de Chrome)" if args.viewport == "movil" else ""),
            "Pruebas": ", ".join(p["id"] for p in elegidas),
        }
        for ficha in elegidas:
            t = Prueba(ej, ficha)
            print(f"{ficha['id']} {ficha['titulo']}…", end=" ", flush=True)
            estado, motivo = "Aprobada", ""
            inicio = time.time()
            try:
                FUNCIONES[ficha["id"]](t)
            except Fallo as e:
                estado, motivo = "Fallida", str(e)
            except Bloqueo as e:
                estado, motivo = "Bloqueada", str(e)
            except TiempoAgotado as e:
                estado, motivo = "Fallida", "La pantalla no llegó al estado esperado a tiempo: " + str(e).splitlines()[0]
            except Exception as e:
                estado, motivo = "Fallida", f"Error inesperado: {type(e).__name__}: {e}"
                traceback.print_exc()
            if estado != "Aprobada":
                try:
                    for contexto_navegador in t.contextos:
                        for pagina in contexto_navegador.pages:
                            t.captura(pagina, "Estado de la pantalla al terminar la prueba")
                except Exception:
                    pass
            t.cerrar()
            ej.resultados.append({
                "prueba": ficha["id"], "flujo": ficha["flujo"], "criterio": ficha["criterio"], "critica": ficha["critica"],
                "estado": estado, "motivo": motivo, "inicio": t.inicio.astimezone().isoformat(timespec="seconds"),
                "duracion_s": round(time.time() - inicio, 1), "esperado": ficha["esperado"], "observado": t.observado,
                "cids_frontend": sorted(c for c in t.cids if c and not c.startswith("aux-")), "evidencias": t.evidencias,
            })
            print(estado + (f": {motivo}" if motivo else ""))
        contexto["Fecha y hora de término"] = ahora_iso()
        conteo = escribir_registro(ej, contexto)
        navegador.close()
    print(f"{ej.id}: {conteo}")


if __name__ == "__main__":
    main()
