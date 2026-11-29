// Panel del cajero (P14): ventas pagadas (S19), emisión de la boleta (S23) y consulta de la boleta (S24).
const ESTADOS_VENDIDOS = ["PAGADO", "EN_PREPARACION", "DESPACHADO", "ENTREGADO"];

async function cargarVentas() {
    const estado = document.getElementById("estado-cajero");
    try {
        const respuesta = await llamarApi("GET", "/orders?limit=100");
        const ventas = respuesta.pedidos.filter((p) => ESTADOS_VENDIDOS.includes(p.estado));
        document.getElementById("cuerpo-cajero").replaceChildren(...ventas.map(filaVenta));
        estado.textContent = ventas.length ? `${ventas.length} ventas pagadas.` : "No hay ventas pagadas.";
    } catch (error) {
        estado.textContent = `No se pudieron cargar las ventas: ${error.message} (ref. ${error.correlacion})`;
    }
}

function mostrarBoleta(boleta) {
    const tarjeta = document.getElementById("boleta");
    const cuerpo = document.getElementById("cuerpo-boleta");
    tarjeta.classList.remove("d-none");
    tarjeta.dataset.pedido = boleta.order_id;
    cuerpo.replaceChildren(
        crearElemento("h3", "fs-4", `Boleta N° ${boleta.numero}`),
        crearElemento("p", "mb-1", `Pedido ${boleta.order_id} · Cliente ${boleta.user_id} · ${formatoFecha(boleta.fecha)}`),
        ...boleta.items.map((i) => crearElemento("div", "", `${i.nombre} x${i.cantidad}: ${formatoCLP(i.subtotal)}`)),
        crearElemento("p", "mt-2 mb-1", `Neto ${formatoCLP(boleta.neto)} · IVA ${formatoCLP(boleta.iva)} · Total ${formatoCLP(boleta.total)}`),
        crearElemento("p", "mb-0", boleta.enviada
            ? "Enviada al correo del cliente."
            : "No se pudo enviar al correo del cliente: vuelve a emitirla para reintentar el envío."),
    );
}

function filaVenta(pedido) {
    const fila = document.createElement("tr");
    fila.dataset.pedido = pedido.id;
    const aviso = document.getElementById("aviso-cajero");
    const emitir = botonAccion("Emitir boleta", "btn-outline-dark", async () => {
        emitir.disabled = true;
        try {
            const boleta = await llamarApi("POST", `/orders/${encodeURIComponent(pedido.id)}/receipt`);
            mostrarAlerta(aviso, "success", `Boleta N° ${boleta.numero} del pedido ${pedido.id}.`);
            mostrarBoleta(boleta);
        } catch (error) {
            alertaDeError(aviso, "No se pudo emitir la boleta: ", error);
        } finally {
            emitir.disabled = false;
        }
    });
    const ver = botonAccion("Ver boleta", "btn-outline-secondary", async () => {
        try {
            mostrarBoleta(await llamarApi("GET", `/orders/${encodeURIComponent(pedido.id)}/receipt`));
        } catch (error) {
            if (error.estado === 404) mostrarAlerta(aviso, "secondary", `El pedido ${pedido.id} todavía no tiene boleta.`);
            else alertaDeError(aviso, "No se pudo cargar la boleta: ", error);
        }
    });
    const acciones = crearElemento("span");
    acciones.append(emitir, ver);
    fila.append(celdaTabla(pedido.id), celdaTabla(formatoFecha(pedido.creado)),
        celdaTabla(crearElemento("span", "badge text-bg-secondary", pedido.estado)), celdaTabla(formatoCLP(pedido.total)), celdaTabla(acciones));
    return fila;
}

function configurarCajero() {
    const aviso = document.getElementById("aviso-cajero");
    if (!aviso || !exigirAcceso(aviso, "cajero", "admin")) return;
    document.getElementById("contenido-cajero").classList.remove("d-none");
    cargarVentas();
}

document.addEventListener("DOMContentLoaded", configurarCajero);
