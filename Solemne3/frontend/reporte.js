// Reporte de ventas (P15): el dueño consulta las ventas por período al servicio de analítica (S25).
function fechaLocal(fecha) {
    const ajustada = new Date(fecha.getTime() - fecha.getTimezoneOffset() * 60000);
    return ajustada.toISOString().slice(0, 10);
}

async function consultarReporte(evento) {
    if (evento) evento.preventDefault();
    const aviso = document.getElementById("aviso-reporte");
    const resultado = document.getElementById("resultado-reporte");
    const desde = document.getElementById("reporte-desde").value;
    const hasta = document.getElementById("reporte-hasta").value;
    if (!desde || !hasta || hasta < desde) {
        mostrarAlerta(aviso, "warning", "Elige un período válido: la fecha final no puede ser anterior a la inicial.");
        return;
    }
    aviso.className = "alert d-none";
    try {
        const reporte = await llamarApi("GET", `/reports/sales?desde=${desde}&hasta=${hasta}`);
        document.getElementById("reporte-total").textContent = formatoCLP(reporte.total_ventas);
        document.getElementById("reporte-cantidad").textContent = reporte.cantidad_pedidos;
        document.getElementById("cuerpo-reporte").replaceChildren(...reporte.por_producto.map((p) => {
            const fila = document.createElement("tr");
            fila.append(celdaTabla(p.nombre), celdaTabla(p.cantidad), celdaTabla(formatoCLP(p.monto)));
            return fila;
        }));
        document.getElementById("reporte-frescura").textContent =
            `Datos procesados hasta el evento N° ${reporte.actualizado_hasta_seq} de pedidos; el reporte acepta hasta ${reporte.retraso_aceptado_s} s de retraso respecto de las ventas recientes.`;
        resultado.classList.remove("d-none");
    } catch (error) {
        resultado.classList.add("d-none");
        alertaDeError(aviso, "No se pudo obtener el reporte: ", error);
    }
}

function configurarReporte() {
    const aviso = document.getElementById("aviso-reporte");
    if (!aviso || !exigirAcceso(aviso, "dueno", "admin")) return;
    document.getElementById("contenido-reporte").classList.remove("d-none");
    const hoy = new Date();
    document.getElementById("reporte-desde").value = fechaLocal(new Date(hoy.getFullYear(), hoy.getMonth(), 1));
    document.getElementById("reporte-hasta").value = fechaLocal(hoy);
    document.getElementById("form-reporte").addEventListener("submit", consultarReporte);
    consultarReporte();
}

document.addEventListener("DOMContentLoaded", configurarReporte);
