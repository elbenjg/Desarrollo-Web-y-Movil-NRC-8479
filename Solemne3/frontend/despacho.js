// Panel de despacho (P13): pedidos pagados en orden de llegada (S19), avance de estado (S22) y eventos en vivo (S33, gRPC → SSE).
const SIGUIENTE_ESTADO = { PAGADO: "EN_PREPARACION", EN_PREPARACION: "DESPACHADO", DESPACHADO: "ENTREGADO" };
let ultimoEvento = "";
let recargaPendiente = null;

async function cargarOrdenes() {
    const estado = document.getElementById("estado-despacho");
    try {
        const respuesta = await llamarApi("GET", "/orders?limit=100");
        const ordenes = respuesta.pedidos
            .filter((p) => SIGUIENTE_ESTADO[p.estado])
            .sort((a, b) => a.creado.localeCompare(b.creado));
        document.getElementById("cuerpo-despacho").replaceChildren(...ordenes.map(filaOrden));
        estado.textContent = ordenes.length ? `${ordenes.length} pedidos por atender, en orden de llegada.` : "No hay pedidos por atender.";
    } catch (error) {
        estado.textContent = `No se pudieron cargar los pedidos: ${error.message} (ref. ${error.correlacion})`;
    }
}

function filaOrden(pedido) {
    const fila = document.createElement("tr");
    fila.dataset.pedido = pedido.id;
    const siguiente = SIGUIENTE_ESTADO[pedido.estado];
    const avanzar = botonAccion(`Pasar a ${siguiente}`, "btn-outline-dark", async () => {
        const aviso = document.getElementById("aviso-despacho");
        avanzar.disabled = true;
        try {
            await llamarApi("PATCH", `/orders/${encodeURIComponent(pedido.id)}/status`, { estado: siguiente });
            mostrarAlerta(aviso, "success", `El pedido ${pedido.id} pasó a ${siguiente}.`);
            cargarOrdenes();
        } catch (error) {
            alertaDeError(aviso, "No se pudo cambiar el estado: ", error);
            avanzar.disabled = false;
        }
    });
    fila.append(
        celdaTabla(pedido.id),
        celdaTabla(formatoFecha(pedido.creado)),
        celdaTabla(crearElemento("span", "badge text-bg-secondary", pedido.estado)),
        celdaTabla(pedido.items.map((i) => `${i.nombre} x${i.cantidad}`).join(", ")),
        celdaTabla(pedido.envio ? `${pedido.envio.direccion}, ${pedido.envio.comuna}` : ""),
        celdaTabla(avanzar),
    );
    return fila;
}

function registrarEvento(evento) {
    const lista = document.getElementById("eventos-despacho");
    const item = crearElemento("li", "", `${formatoFecha(evento.fecha)} · ${evento.order_id} → ${evento.estado}`);
    lista.prepend(item);
    while (lista.children.length > 8) lista.lastChild.remove();
    clearTimeout(recargaPendiente);
    recargaPendiente = setTimeout(cargarOrdenes, 300);
}

function procesarBloque(bloque) {
    let id = "";
    let tipo = "message";
    let datos = "";
    bloque.split("\n").forEach((linea) => {
        if (linea.startsWith("id:")) id = linea.slice(3).trim();
        else if (linea.startsWith("event:")) tipo = linea.slice(6).trim();
        else if (linea.startsWith("data:")) datos += linea.slice(5).trim();
    });
    if (id) ultimoEvento = id;
    if (tipo === "estado" && datos) registrarEvento(JSON.parse(datos));
}

async function escucharEventos() {
    const indicador = document.getElementById("indicador-vivo");
    while (obtenerSesion()) {
        try {
            const cabeceras = ultimoEvento ? { "Last-Event-ID": ultimoEvento } : {};
            const respuesta = await llamarApi("GET", "/dispatch/events", undefined, { flujo: true, cabeceras });
            mostrarAlerta(indicador, "success", "En vivo: conectado al seguimiento de pedidos.");
            const lector = respuesta.body.getReader();
            const decodificador = new TextDecoder();
            let pendiente = "";
            for (;;) {
                const { value, done } = await lector.read();
                if (done) break;
                pendiente += decodificador.decode(value, { stream: true }).replaceAll("\r\n", "\n");
                let corte;
                while ((corte = pendiente.indexOf("\n\n")) >= 0) {
                    procesarBloque(pendiente.slice(0, corte));
                    pendiente = pendiente.slice(corte + 2);
                }
            }
            mostrarAlerta(indicador, "secondary", "La conexión en vivo terminó; reconectando…");
        } catch (error) {
            mostrarAlerta(indicador, "warning", `Sin conexión en vivo (${error.message}); reintentando en 3 segundos…`);
        }
        await new Promise((r) => setTimeout(r, 3000));
    }
}

function configurarDespacho() {
    const aviso = document.getElementById("aviso-despacho");
    if (!aviso || !exigirAcceso(aviso, "despacho", "admin")) return;
    document.getElementById("contenido-despacho").classList.remove("d-none");
    cargarOrdenes();
    escucharEventos();
}

document.addEventListener("DOMContentLoaded", configurarDespacho);
