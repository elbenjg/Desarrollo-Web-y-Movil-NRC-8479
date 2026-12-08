# Apoyo de la prueba P31 (protocolo responsivo): recorre cada pantalla en un viewport móvil, mide desbordes y guarda capturas.
# Uso: py tests\e2e\responsivo.py [carpeta]   (con los contenedores levantados y datos recién restaurados)
import json
import sys
from datetime import datetime
from pathlib import Path

from playwright.sync_api import sync_playwright

from recorridos import CUENTAS, ENVIO, WEB, Ejecucion, Prueba, pedido_pagado_por_api

RAIZ = Path(__file__).resolve().parents[2]
PANTALLAS = [
    (None, "index.html"), (None, "pedidos_online.html"), (None, "carrito.html"), (None, "registrarse.html"),
    (None, "verificar_correo.html"), (None, "iniciar_sesion.html"), (None, "contacto.html"),
    ("ana", "pago.html?pedido={pedido}"), ("ana", "mis_pedidos.html"), ("ana", "mi_cuenta.html"),
    ("admin", "inventario.html"), ("admin", "administracion.html"), ("despacho", "despacho.html"),
    ("cajero", "cajero.html"), ("dueno", "reporte.html"),
]
MEDIR = """() => {
    const ancho = window.innerWidth;
    const desborde = document.documentElement.scrollWidth - ancho;
    const fuera = [...document.querySelectorAll('button, a.btn, input, select, textarea')]
        .filter(e => e.offsetParent !== null && !e.closest('.table-responsive'))
        .filter(e => { const r = e.getBoundingClientRect(); return r.right > ancho + 1 || r.left < -1; })
        .map(e => e.id || e.textContent.trim().slice(0, 30) || e.tagName);
    return {ancho, desborde_px: desborde, controles_fuera: fuera};
}"""


class Argumentos:
    run = sys.argv[1] if len(sys.argv) > 1 else "P31"
    viewport = "movil"


def main():
    with sync_playwright() as p:
        navegador = p.chromium.launch(channel="chrome")
        ej = Ejecucion(Argumentos(), navegador)
        t = Prueba(ej, {"id": "REV"})
        t.carpeta = ej.carpeta
        pedido_pagado_por_api(t, [{"product_id": 2, "cantidad": 2}])
        pedido = t.api("POST", "/orders", "ana", {"items": [{"product_id": 1, "cantidad": 1}], "envio": ENVIO}).json()["id"]
        inicio = datetime.now().astimezone().isoformat(timespec="seconds")
        filas, aprobada = [], True
        for cuenta, ruta in PANTALLAS:
            ruta = ruta.format(pedido=pedido)
            pagina = t.pagina(cuenta)
            if ruta == "carrito.html":
                pagina.goto(f"{WEB}/index.html")
                pagina.evaluate("localStorage.setItem('fn_carrito', JSON.stringify([{id: 1, cantidad: 2}, {id: 3, cantidad: 1}]))")
            pagina.goto(f"{WEB}/{ruta}")
            pagina.wait_for_load_state("load")
            pagina.wait_for_timeout(1500)
            if ruta == "mis_pedidos.html":
                pagina.locator(f"tr[data-pedido='{pedido}'] button").click()
                pagina.locator("#cuerpo-detalle table").wait_for()
            medida = pagina.evaluate(MEDIR)
            ok = medida["desborde_px"] <= 0 and not medida["controles_fuera"]
            aprobada &= ok
            t.captura(pagina, f"{ruta.split('?')[0]} en móvil 390 x 844" + (f" como {CUENTAS[cuenta]}" if cuenta else ""))
            filas.append({"pantalla": ruta.split("?")[0], "cuenta": CUENTAS.get(cuenta, "sin sesión"), **medida,
                          "resultado": "Sin desborde" if ok else "Con desborde", "captura": t.evidencias[-1]["id"]})
            print(f"{ruta.split('?')[0]:28} desborde {medida['desborde_px']:>4} px, fuera {medida['controles_fuera']}")
        t.cerrar()
        navegador.close()
    resultado = {"prueba": "P31", "estado": "Aprobada" if aprobada else "Fallida", "inicio": inicio,
                 "medicion": filas, "evidencias": t.evidencias}
    (ej.carpeta / "resultado.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")
    print("P31:", resultado["estado"])


if __name__ == "__main__":
    main()
