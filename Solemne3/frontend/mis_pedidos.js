// Mis pedidos (P11): lista y detalle de los pedidos propios con GraphQL (G02, G01), anulación (S21) y boleta (S24).
const POR_PAGINA_PEDIDOS = 5;
const CONSULTA_PEDIDOS = `query($pagina: Int, $porPagina: Int) {
  pedidos(pagina: $pagina, porPagina: $porPagina) { total pedidos { id estado total creado } }
}`;
const CONSULTA_DETALLE = `query($id: ID!) {
  resumenPedido(id: $id) {
    id estado total creado motivoAnulacion
    items { nombre cantidad subtotal producto { categoria disponible } }
    pagos { estado metodo monto }
    envio { direccion comuna provincia region }
  }
}`;
const ESTADOS_ANULABLES = ["PENDIENTE_PAGO", "PAGADO"];
const ESTADOS_CON_BOLETA = ["PAGADO", "EN_PREPARACION", "DESPACHADO", "ENTREGADO"];
let paginaPedidos = 1;

async function cargarPedidos(pagina = paginaPedidos) {
    paginaPedidos = pagina;
    const estado = document.getElementById("estado-pedidos");
    const contenedor = document.getElementById("contenedor-tabla-pedidos");
    const paginacion = document.getElementById("paginacion-pedidos");
    estado.textContent = "Cargando tus pedidos…";
    estado.classList.remove("d-none");

    let respuesta;
    try {
        respuesta = await consultarGraphql(CONSULTA_PEDIDOS, { pagina, porPagina: POR_PAGINA_PEDIDOS });
    } catch (error) {
        estado.textContent = `No se pudieron cargar tus pedidos: ${error.message} (ref. ${error.correlacion})`;
        return;
    }
    if (respuesta.errors || !respuesta.data || !respuesta.data.pedidos) {
        estado.textContent = `No se pudieron cargar tus pedidos: ${mensajeDeError(respuesta)}`;
        return;
    }
    const { total, pedidos } = respuesta.data.pedidos;
    if (total === 0) {
        estado.textContent = "Todavía no tienes pedidos.";
        contenedor.classList.add("d-none");
        paginacion.replaceChildren();
        return;
    }
    document.getElementById("cuerpo-pedidos").replaceChildren(...pedidos.map(filaPedido));
    estado.classList.add("d-none");
    contenedor.classList.remove("d-none");

    const paginas = Math.ceil(total / POR_PAGINA_PEDIDOS);
    const anterior = botonAccion("Anterior", "btn-outline-dark", () => cargarPedidos(pagina - 1));
    anterior.disabled = pagina <= 1;
    const siguiente = botonAccion("Siguiente", "btn-outline-dark", () => cargarPedidos(pagina + 1));
    siguiente.disabled = pagina >= paginas;
    paginacion.replaceChildren(anterior, crearElemento("span", "align-self-center", `Página ${pagina} de ${paginas}`), siguiente);
}

function filaPedido(pedido) {
    const fila = document.createElement("tr");
    fila.dataset.pedido = pedido.id;
    fila.append(
        celdaTabla(pedido.id),
        celdaTabla(formatoFecha(pedido.creado)),
        celdaTabla(crearElemento("span", "badge text-bg-secondary", pedido.estado)),
        celdaTabla(formatoCLP(pedido.total)),
        celdaTabla(botonAccion("Ver detalle", "btn-outline-dark", () => verDetalle(pedido.id))),
    );
    return fila;
}

function tablaItems(items) {
    const titulos = ["Producto", "Categoría", "Disponible hoy", "Cantidad", "Subtotal"];
    const tabla = crearElemento("table", "table table-sm tabla-movil");
    const cabecera = document.createElement("thead");
    const filaTitulos = document.createElement("tr");
    titulos.forEach((t) => filaTitulos.append(crearElemento("th", "", t)));
    cabecera.append(filaTitulos);
    const cuerpo = document.createElement("tbody");
    items.forEach((item) => {
        const fila = document.createElement("tr");
        const producto = item.producto;
        fila.append(
            celdaTabla(item.nombre),
            celdaTabla(producto ? producto.categoria : "No disponible"),
            celdaTabla(producto ? (producto.disponible ? "Sí" : "No") : "No disponible"),
            celdaTabla(item.cantidad),
            celdaTabla(formatoCLP(item.subtotal)),
        );
        [...fila.children].forEach((celda, i) => { celda.dataset.etiqueta = titulos[i]; });
        cuerpo.append(fila);
    });
    tabla.append(cabecera, cuerpo);
    const envoltorio = crearElemento("div", "table-responsive");
    envoltorio.append(tabla);
    return envoltorio;
}

async function verDetalle(id) {
    const seccion = document.getElementById("detalle-pedido");
    const cuerpo = document.getElementById("cuerpo-detalle");
    seccion.classList.remove("d-none");
    seccion.dataset.pedido = id;
    cuerpo.replaceChildren(crearElemento("p", "", "Cargando el detalle…"));

    let respuesta;
    try {
        respuesta = await consultarGraphql(CONSULTA_DETALLE, { id });
    } catch (error) {
        cuerpo.replaceChildren(crearElemento("div", "alert alert-danger", `No se pudo cargar el pedido: ${error.message} (ref. ${error.correlacion})`));
        return;
    }
    const pedido = respuesta.data && respuesta.data.resumenPedido;
    if (!pedido) {
        cuerpo.replaceChildren(crearElemento("div", "alert alert-danger", `No se pudo cargar el pedido: ${mensajeDeError(respuesta)}`));
        return;
    }

    const partes = [
        crearElemento("h3", "fs-4", `Pedido ${pedido.id}`),
        crearElemento("p", "mb-2", `Estado: ${pedido.estado} · Creado: ${formatoFecha(pedido.creado)} · Total: ${formatoCLP(pedido.total)}`),
    ];
    if (respuesta.errors && respuesta.errors.length) {
        const aviso = crearElemento("div", "alert alert-warning",
            `Parte de la información no está disponible: ${respuesta.errors.map((e) => e.message).join("; ")}. Lo que falta aparece como "No disponible".`);
        aviso.id = "aviso-detalle-incompleto";
        partes.push(aviso);
    }
    partes.push(tablaItems(pedido.items));

    const pagos = pedido.pagos === null
        ? "Pagos: No disponible"
        : `Pagos: ${pedido.pagos.length ? pedido.pagos.map((p) => `${p.metodo} ${formatoCLP(p.monto)} (${p.estado})`).join(", ") : "sin pagos registrados"}`;
    partes.push(crearElemento("p", "mb-1", pagos));
    const envio = pedido.envio;
    partes.push(crearElemento("p", "mb-1", envio ? `Envío: ${envio.direccion}, ${envio.comuna}, ${envio.provincia}, ${envio.region}` : "Envío: No disponible"));
    if (pedido.motivoAnulacion) partes.push(crearElemento("p", "mb-1", `Motivo de anulación: ${pedido.motivoAnulacion}`));

    const aviso = crearElemento("div", "alert d-none");
    aviso.id = "aviso-accion-pedido";
    aviso.setAttribute("role", "status");
    const acciones = crearElemento("div", "mt-3");
    if (pedido.estado === "PENDIENTE_PAGO") {
        const pagar = crearEnlace(`pago.html?pedido=${encodeURIComponent(pedido.id)}`, "Pagar");
        pagar.className = "btn btn-sm btn-success me-1 mb-1";
        acciones.append(pagar);
    }
    if (ESTADOS_CON_BOLETA.includes(pedido.estado)) {
        acciones.append(botonAccion("Ver boleta", "btn-outline-dark", () => verBoleta(pedido.id, aviso)));
    }
    if (ESTADOS_ANULABLES.includes(pedido.estado)) acciones.append(formularioAnulacion(pedido.id, aviso));
    partes.push(acciones, aviso);
    cuerpo.replaceChildren(...partes);
}

function formularioAnulacion(id, aviso) {
    const form = crearElemento("form", "d-flex flex-wrap gap-2 mt-2");
    form.id = "form-anular";
    const motivo = document.createElement("input");
    motivo.className = "form-control form-control-sm";
    motivo.style.maxWidth = "320px";
    motivo.id = "input-motivo-anulacion";
    motivo.placeholder = "Motivo de la anulación";
    motivo.maxLength = 300;
    motivo.setAttribute("aria-label", "Motivo de la anulación");
    const boton = crearElemento("button", "btn btn-sm btn-outline-danger", "Anular pedido");
    boton.type = "submit";
    form.append(motivo, boton);
    form.addEventListener("submit", async (evento) => {
        evento.preventDefault();
        if (motivo.value.trim().length < 5) {
            mostrarAlerta(aviso, "warning", "Escribe un motivo de al menos 5 caracteres.");
            return;
        }
        boton.disabled = true;
        try {
            await llamarApi("POST", `/orders/${encodeURIComponent(id)}/cancel`, { motivo: motivo.value.trim() });
            await cargarPedidos();
            await verDetalle(id);
            mostrarAlerta(document.getElementById("aviso-accion-pedido"), "success", `El pedido ${id} quedó anulado.`);
        } catch (error) {
            alertaDeError(aviso, "No se pudo anular el pedido: ", error);
            boton.disabled = false;
        }
    });
    return form;
}

async function verBoleta(id, aviso) {
    try {
        const boleta = await llamarApi("GET", `/orders/${encodeURIComponent(id)}/receipt`);
        mostrarAlerta(aviso, "info",
            `Boleta N° ${boleta.numero} del ${formatoFecha(boleta.fecha)}: neto ${formatoCLP(boleta.neto)}, IVA ${formatoCLP(boleta.iva)}, total ${formatoCLP(boleta.total)}.`);
    } catch (error) {
        if (error.estado === 404) mostrarAlerta(aviso, "secondary", "Aún no se emite la boleta de este pedido.");
        else alertaDeError(aviso, "No se pudo cargar la boleta: ", error);
    }
}

function configurarMisPedidos() {
    const aviso = document.getElementById("aviso-pedidos");
    if (!aviso || !exigirAcceso(aviso, "cliente")) {
        const estado = document.getElementById("estado-pedidos");
        if (estado) estado.classList.add("d-none");
        return;
    }
    cargarPedidos(1);
}

document.addEventListener("DOMContentLoaded", configurarMisPedidos);
