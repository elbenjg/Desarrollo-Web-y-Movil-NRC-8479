# Consolida las ejecuciones formales (Etapa 6): conteos, indicadores, matriz de trazabilidad e índice de evidencias.
# Uso: py tests\e2e\resultados.py RUN09 RUN10 RUN11 RUN12 P31-v3   (ejecuciones de la versión final y la revisión P31)
import csv
import json
import sys
from pathlib import Path

from plan import CRITERIOS, PRUEBAS, VERSION_PROTOCOLO

RAIZ = Path(__file__).resolve().parents[2]
EVIDENCIAS = RAIZ / "evidencias"
REQUISITOS = {
    "RF1": "El cliente arma un pedido con los productos disponibles de la carta",
    "RF2": "El pedido se prepara solo después de confirmado el pago",
    "RF3": "El cliente puede anular una compra indicando el motivo",
    "RF4": "Las ventas se asocian a un cajero y solo a clientes registrados",
    "RF5": "Registro de clientes con sus datos y validación real del correo",
    "RF6": "El registro lo hace el cliente en la web o el administrador",
    "RF7": "Consultar y actualizar la disponibilidad de los productos",
    "RF8": "Emitir una boleta digital por venta y enviarla al correo del cliente",
    "RF9": "Reporte de ventas por período para el dueño",
    "RF10": "Mantenedores de productos, usuarios y clientes",
    "RF11": "Validación del correo mediante una API de mensajería",
    "RF12": "Autenticación y acceso según el perfil",
    "RF13": "Órdenes de despacho en orden de llegada",
    "RF14": "Pago en una plataforma externa",
    "RF15": "Formulario de contacto",
}
FLUJOS = {
    "F01": ("iniciar_sesion.html", "Todos", "S07, S08 (gateway, auth, Vault)"),
    "F02": ("inventario.html", "admin, dueño", "S01, S03–S06 (inventory)"),
    "F03": ("pedidos_online.html", "Visitante", "S01 (inventory)"),
    "F04": ("carrito.html", "Cliente", "S18 (orders, inventory)"),
    "F05": ("pago.html", "Cliente", "S26–S28 (payments, orders, proveedor de prueba)"),
    "F06": ("mis_pedidos.html", "Cliente", "S32 G01/G02 (GraphQL: orders, inventory, payments)"),
    "F07": ("mis_pedidos.html", "Cliente", "S21 (orders, inventory)"),
    "F08": ("registrarse.html, verificar_correo.html", "Visitante, admin", "S09, S10 (clients, auth, correo de prueba)"),
    "F09": ("mi_cuenta.html", "Cliente", "S11, S12 (clients)"),
    "F10": ("contacto.html", "Visitante", "S17 (clients)"),
    "F11": ("administracion.html", "admin", "S13–S16 (clients, auth)"),
    "F12": ("administracion.html", "admin", "S29–S31 (auth)"),
    "F13": ("despacho.html", "despacho, admin", "S19, S22, S33 (orders, gRPC → SSE)"),
    "F14": ("cajero.html", "cajero, admin", "S19, S23, S24 (orders, clients)"),
    "F15": ("reporte.html", "dueño, admin", "S25 (analytics, gRPC)"),
    "Responsivo": ("Todas las de los recorridos críticos", "Todos", "Mismo backend"),
}
DOBLES = {
    "RF8": "el envío de la boleta llega a la bandeja de prueba, no a un correo real",
    "RF11": "el correo es un doble de prueba: se comprobó el flujo con la bandeja, no con una API de mensajería real",
    "RF14": "el proveedor de pagos es un doble de prueba: se comprobó el contrato del aviso firmado, no un proveedor real",
}


def fecha(iso):
    return "-".join(reversed(iso[:10].split("-")))


def carpeta(nombre):
    return next(EVIDENCIAS.glob(f"*/{nombre}"))


def cargar(ids, carpeta_p31):
    corridas = []
    for rid in ids:
        datos = json.loads((carpeta(rid) / "registro.json").read_text(encoding="utf-8"))
        corridas.append(datos)
    manual = carpeta(carpeta_p31) / "resultado.json" if carpeta_p31 else None
    p31 = json.loads(manual.read_text(encoding="utf-8")) if manual and manual.exists() else None
    return corridas, p31


def consolidar(corridas, p31):
    por_prueba = {p["id"]: [] for p in PRUEBAS}
    for corrida in corridas:
        for r in corrida["resultados"]:
            por_prueba[r["prueba"]].append((corrida["Ejecución"], r))
    if p31:
        por_prueba["P31"].append(("P31-MANUAL", p31))
    consolidado = {}
    for pid, lista in por_prueba.items():
        estados = {r["estado"] for _, r in lista}
        if not lista:
            consolidado[pid] = "No ejecutada"
        elif estados == {"Aprobada"}:
            consolidado[pid] = "Aprobada"
        elif estados == {"Fallida"}:
            consolidado[pid] = "Fallida"
        elif estados == {"Bloqueada"}:
            consolidado[pid] = "Bloqueada"
        elif "Aprobada" in estados and "Fallida" in estados:
            consolidado[pid] = "Intermitente"
        else:
            consolidado[pid] = "Fallida" if "Fallida" in estados else "Bloqueada"
    return por_prueba, consolidado


def pruebas_de(rf):
    criterios = {ca for ca, (_, rfs, _) in CRITERIOS.items() if rf in [x.strip() for x in rfs.split(",")]}
    return [p["id"] for p in PRUEBAS if p["criterio"] in criterios]


def conclusion(rf, consolidado):
    pruebas = pruebas_de(rf)
    estados = [consolidado[p] for p in pruebas]
    if not pruebas:
        return "No demostrado", "Sin pruebas definidas"
    if all(e == "Aprobada" for e in estados):
        if rf in DOBLES:
            return "Parcialmente demostrado", DOBLES[rf][0].upper() + DOBLES[rf][1:]
        return "Demostrado en el entorno evaluado", "Entorno local, datos ficticios, emulación móvil"
    if any(e == "Aprobada" for e in estados):
        return "Parcialmente demostrado", "Hay pruebas no aprobadas: " + ", ".join(p for p, e in zip(pruebas, estados) if e != "Aprobada")
    return "No demostrado", "Ninguna prueba aprobada"


def main():
    ids = [a for a in sys.argv[1:] if a.startswith("RUN")]
    carpeta_p31 = next((a for a in sys.argv[1:] if a.startswith("P31")), None)
    corridas, p31 = cargar(ids, carpeta_p31)
    por_prueba, consolidado = consolidar(corridas, p31)
    version = {c["Versión"] for c in corridas}

    planificadas = len(PRUEBAS)
    ejecutadas = [p for p, e in consolidado.items() if e in ("Aprobada", "Fallida", "Intermitente")]
    aprobadas = [p for p, e in consolidado.items() if e == "Aprobada"]
    bloqueadas = [p for p, e in consolidado.items() if e == "Bloqueada"]
    no_ejecutadas = [p for p, e in consolidado.items() if e == "No ejecutada"]
    fallidas = [p for p, e in consolidado.items() if e in ("Fallida", "Intermitente")]
    cubiertos = [rf for rf in REQUISITOS if pruebas_de(rf)]
    demostrados = [rf for rf in REQUISITOS if conclusion(rf, consolidado)[0] == "Demostrado en el entorno evaluado"]
    repeticiones = sum(len(v) for v in por_prueba.values())

    def pct(a, b):
        return f"{a}/{b} = {a * 100 / b:.1f} %" if b else "no calculable (denominador 0)"

    lineas = [
        "# Etapa 6. Resultados, indicadores y conclusiones por requisito",
        "",
        "Este documento lo genera `tests/e2e/resultados.py` a partir de los registros de las ejecuciones; los números no se "
        "escribieron a mano.",
        "",
        f"- **Versión evaluada:** {', '.join(sorted(version))} (las cuatro ejecuciones formales corresponden a la misma versión).",
        f"- **Protocolo:** {VERSION_PROTOCOLO}.",
        f"- **Ejecuciones consolidadas:** {', '.join(ids)}" + (" y la revisión manual P31." if p31 else "."),
        "- **Regla para consolidar repeticiones (definida en el protocolo):** una prueba cuenta como aprobada solo si "
        "aprobó en todas sus ejecuciones de la versión evaluada; si aprobó en unas y falló en otras se informa como "
        "intermitente y no cuenta como aprobada.",
        "",
        "## Ejecuciones",
        "",
        "| Ejecución | Fecha | Viewport | Pruebas | Aprobadas | Fallidas | Bloqueadas |",
        "|---|---|---|---|---|---|---|",
    ]
    for c in corridas:
        res = c["resultados"]
        lineas.append(f"| {c['Ejecución']} | {fecha(c['Fecha y hora de inicio'])} | {c['Viewport'].replace('movil', 'móvil')} | {len(res)} | "
                      f"{sum(r['estado'] == 'Aprobada' for r in res)} | {sum(r['estado'] == 'Fallida' for r in res)} | "
                      f"{sum(r['estado'] == 'Bloqueada' for r in res)} |")
    if p31:
        lineas.append(f"| P31 (revisión manual) | {fecha(p31['inicio'])} | móvil 390 x 844 | 1 | {int(p31['estado'] == 'Aprobada')} | "
                      f"{int(p31['estado'] == 'Fallida')} | 0 |")
    lineas += [
        "",
        f"En total hubo **{repeticiones} ejecuciones de pruebas** (contando repeticiones) sobre **{planificadas} pruebas distintas** "
        "planificadas.",
        "",
        "## Resultado por prueba",
        "",
        "| Prueba | Criterio | Escenario | Recorrido | " + " | ".join(ids) + (" | Manual" if p31 else "") + " | Consolidado |",
        "|---|---|---|---|" + "---|" * (len(ids) + (1 if p31 else 0)) + "---|",
    ]
    for p in PRUEBAS:
        estados = {rid: r["estado"] for rid, r in por_prueba[p["id"]]}
        celdas = [estados.get(rid, "—") for rid in ids] + ([estados.get("P31-MANUAL", "—")] if p31 else [])
        lineas.append(f"| {p['id']} | {p['criterio']} | {p['tipo']} | {p['critica'] or '—'} | " + " | ".join(celdas) +
                      f" | {consolidado[p['id']]} |")
    lineas += [
        "",
        "## Conteos de pruebas distintas",
        "",
        "| Estado consolidado | Pruebas | IDs |",
        "|---|---|---|",
        f"| Aprobadas | {len(aprobadas)} | {', '.join(aprobadas) or '—'} |",
        f"| Fallidas o intermitentes | {len(fallidas)} | {', '.join(fallidas) or '—'} |",
        f"| Bloqueadas | {len(bloqueadas)} | {', '.join(bloqueadas) or '—'} |",
        f"| No ejecutadas | {len(no_ejecutadas)} | {', '.join(no_ejecutadas) or '—'} |",
        "",
        "## Indicadores",
        "",
        "| Indicador | Definición | Valor | Cuidado de interpretación |",
        "|---|---|---|---|",
        f"| Cobertura del diseño | Requisitos con criterios y pruebas definidos / requisitos en alcance | {pct(len(cubiertos), len(REQUISITOS))} | Mide planificación, no logro |",
        f"| Ejecución del plan | Pruebas distintas con resultado aprobado o fallido / pruebas planificadas | {pct(len(ejecutadas), planificadas)} | Bloqueadas: {len(bloqueadas)}; no ejecutadas: {len(no_ejecutadas)} |",
        f"| Aprobación observada | Pruebas distintas aprobadas / pruebas distintas ejecutadas | {pct(len(aprobadas), len(ejecutadas))} | Consolida {repeticiones} ejecuciones con la regla de arriba |",
        f"| Logro demostrado | Requisitos con criterios cumplidos y evidencia suficiente / requisitos en alcance | {pct(len(demostrados), len(REQUISITOS))} | Los requisitos que dependen de un doble de prueba cuentan como parciales |",
        "",
        "Los porcentajes describen esta versión en este entorno; no equivalen a una probabilidad de éxito en producción.",
        "",
        "## Conclusión por requisito",
        "",
        "| Requisito | Pruebas | Resultado | Límite de validez |",
        "|---|---|---|---|",
    ]
    for rf, texto in REQUISITOS.items():
        estado, limite = conclusion(rf, consolidado)
        lineas.append(f"| {rf} {texto} | {', '.join(pruebas_de(rf))} | {estado} | {limite} |")
    (RAIZ / "docs" / "validacion" / "05_resultados.md").write_text("\n".join(lineas) + "\n", encoding="utf-8")

    with open(RAIZ / "docs" / "validacion" / "matriz_trazabilidad.csv", "w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.writer(archivo, delimiter=";")
        escritor.writerow(["Requisito", "Flujo", "Pantalla", "Rol", "Servicio o integración", "Criterio", "Prueba",
                           "Ejecuciones", "Evidencias", "Resultado de la prueba", "Conclusión del requisito"])
        for rf in REQUISITOS:
            for pid in pruebas_de(rf):
                ficha = next(p for p in PRUEBAS if p["id"] == pid)
                pantalla, rol, servicio = FLUJOS[ficha["flujo"]]
                ejecs = por_prueba[pid]
                evid = [e["id"] for _, r in ejecs for e in r.get("evidencias", [])]
                escritor.writerow([rf, ficha["flujo"], pantalla, rol, servicio, ficha["criterio"], pid,
                                   ", ".join(rid for rid, _ in ejecs), ", ".join(evid), consolidado[pid], conclusion(rf, consolidado)[0]])

    indice = ["# Índice de evidencias", "",
              "Hay una carpeta por versión del sistema (las de la bitácora; la final es `v2.6/`). Cada evidencia tiene un ID con la "
              "forma `<ejecución>-<prueba>-E<n>` y está en `evidencias/<versión>/<ejecución>/<prueba>/`. "
              "Las capturas son JPEG; las solicitudes y los datos son JSON sin contraseñas ni tokens; los logs son las líneas de "
              "los contenedores que llevan los identificadores de correlación de la prueba. El registro de cada ejecución está en "
              "`evidencias/<versión>/<ejecución>/REGISTRO.md`. Los ensayos de depuración (ENSAYO1 a ENSAYO3, en `evidencias/ensayos/`) "
              "son anteriores al protocolo y no se consolidan.", "",
              "En los registros de las ejecuciones, el script guardaba el identificador del commit; lo reemplazamos por el número "
              "de versión que le corresponde y ajustamos las rutas a la carpeta de su versión, sin cambiar ningún resultado.", ""]
    for carpeta_run in sorted(EVIDENCIAS.glob("*/RUN*")):
        c = json.loads((carpeta_run / "registro.json").read_text(encoding="utf-8"))
        final = c["Versión"] == corridas[0]["Versión"]
        nota = "versión final, se consolida" if c["Ejecución"] in ids else ("versión final, ejecución dirigida" if final else "versión anterior, no se consolida")
        indice += [f"## {c['Ejecución']} ({c['Viewport'].replace('movil', 'móvil')}; versión {c['Versión']}; {nota})", "",
                   "| Evidencia | Descripción | Archivo |", "|---|---|---|"]
        for r in c["resultados"]:
            for e in r["evidencias"]:
                indice.append(f"| {e['id']} | {e['descripcion']} | `{e['archivo']}` |")
        indice.append("")
    for carpeta_p in sorted(EVIDENCIAS.glob("*/P31*")):
        revision = json.loads((carpeta_p / "resultado.json").read_text(encoding="utf-8"))
        nota = "versión final, se consolida" if carpeta_p.name == carpeta_p31 else "versión anterior, no se consolida"
        indice += [f"## {carpeta_p.name}: revisión responsiva P31 ({revision['estado']}; {nota})", "",
                   "| Evidencia | Descripción | Archivo |", "|---|---|---|"]
        indice += [f"| {e['id']} | {e['descripcion']} | `{e['archivo']}` |" for e in revision.get("evidencias", [])]
        indice.append("")
    indice += ["## Regresión del backend", "", "| Evidencia | Descripción | Archivo |", "|---|---|---|"]
    for archivo in sorted(EVIDENCIAS.glob("*/REGRESION-pytest*.txt")):
        indice.append(f"| {archivo.stem} | Salida de la suite de 42 pruebas de API ({archivo.read_text(encoding='utf-8-sig').splitlines()[0]}) | `{archivo.relative_to(RAIZ).as_posix()}` |")
    indice.append("")
    (EVIDENCIAS / "INDICE.md").write_text("\n".join(indice), encoding="utf-8")
    print(f"aprobadas {len(aprobadas)}/{len(ejecutadas)} ejecutadas de {planificadas}; requisitos demostrados {len(demostrados)}/{len(REQUISITOS)}")


if __name__ == "__main__":
    main()
