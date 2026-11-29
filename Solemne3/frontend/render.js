// Carta en línea y carrito: dibujan los productos que entrega la API, con estados de carga, vacío y error.
function tarjetaProducto(producto) {
    const columna = crearElemento("div", "col-sm-6 col-md-4 col-lg-3");
    const tarjeta = crearElemento("div", "tarjeta-producto");
    const imagen = document.createElement("img");
    imagen.src = producto.imagen || "";
    imagen.alt = producto.nombre;
    const cuerpo = crearElemento("div", "cuerpo");
    const boton = crearElemento("button", "btn-marca mt-3", producto.agotado ? "Sin stock" : "Agregar al carrito");
    boton.type = "button";
    boton.disabled = producto.agotado;
    boton.dataset.producto = producto.id;
    boton.addEventListener("click", () => agregarAlCarrito(producto.id));
    cuerpo.append(
        crearElemento("div", "categoria", producto.categoria),
        crearElemento("div", "nombre", producto.nombre),
        crearElemento("div", "precio", formatoCLP(producto.precio)),
        boton,
    );
    tarjeta.append(imagen, cuerpo);
    columna.append(tarjeta);
    return columna;
}

async function renderizarProductos() {
    const contenedor = document.getElementById("contenedor-productos");
    if (!contenedor) return;
    contenedor.replaceChildren(crearElemento("p", "fs-5", "Cargando la carta…"));
    try {
        await cargarCatalogo();
    } catch (error) {
        contenedor.replaceChildren(crearElemento("div", "alert alert-danger",
            `No se pudo cargar la carta: ${error.message} (ref. ${error.correlacion})`));
        return;
    }
    const productos = obtenerProductos();
    if (productos.length === 0) {
        contenedor.replaceChildren(crearElemento("p", "fs-5", "Por ahora no hay productos disponibles."));
        return;
    }
    const categorias = [...new Set(productos.map((p) => p.categoria))];
    contenedor.replaceChildren(...categorias.flatMap((categoria) => {
        const fila = crearElemento("div", "row g-4 mb-2");
        productos.filter((p) => p.categoria === categoria).forEach((p) => fila.append(tarjetaProducto(p)));
        return [crearElemento("h3", "subtitulo fs-3 text-start mb-3 mt-4", categoria), fila];
    }));
}

function filaCarrito(item) {
    const fila = crearElemento("div", "fila-carrito d-flex align-items-center justify-content-between mb-2");
    fila.dataset.id = item.id;
    const datos = crearElemento("div", "flex-grow-1 text-start");
    datos.append(crearElemento("div", "fw-bold", item.nombre), crearElemento("div", "text-muted small", `${formatoCLP(item.precio)} c/u`));
    if (item.agotado) datos.append(crearElemento("div", "text-danger small fw-bold", "Sin stock: quítalo para continuar"));
    const cantidad = document.createElement("input");
    cantidad.type = "number";
    cantidad.min = "1";
    cantidad.max = String(MAX_POR_PRODUCTO);
    cantidad.value = item.cantidad;
    cantidad.setAttribute("aria-label", `Cantidad de ${item.nombre}`);
    cantidad.addEventListener("change", () => cambiarCantidadCarrito(item.id, cantidad.value));
    const subtotal = crearElemento("div", "fw-bold mx-3", formatoCLP(item.subtotal));
    subtotal.style.minWidth = "90px";
    const quitar = crearElemento("button", "btn btn-sm btn-outline-danger", "×");
    quitar.type = "button";
    quitar.setAttribute("aria-label", `Quitar ${item.nombre}`);
    quitar.addEventListener("click", () => quitarDelCarrito(item.id));
    fila.append(datos, cantidad, subtotal, quitar);
    return fila;
}

async function renderizarCarrito(recargar = true) {
    const contenedor = document.getElementById("contenedor-carrito");
    if (!contenedor) return;
    const totalEl = document.getElementById("total-carrito");
    const btnPagar = document.getElementById("btn-pasar-pago");

    if (recargar) {
        try {
            await cargarCatalogo();
        } catch (error) {
            contenedor.replaceChildren(crearElemento("div", "alert alert-danger",
                `No se pudo cargar el carrito: ${error.message} (ref. ${error.correlacion})`));
            if (btnPagar) btnPagar.disabled = true;
            return;
        }
    }

    const items = obtenerCarritoDetallado();
    if (items.length === 0) {
        const ver = crearEnlace("pedidos_online.html", "Ver catálogo");
        ver.className = "btn-marca-outline";
        contenedor.replaceChildren(crearElemento("p", "fs-5", "Tu carrito está vacío."), ver);
        if (totalEl) totalEl.textContent = formatoCLP(0);
        if (btnPagar) btnPagar.disabled = true;
        return;
    }
    contenedor.replaceChildren(...items.map(filaCarrito));
    if (totalEl) totalEl.textContent = formatoCLP(calcularTotalCarrito());
    if (btnPagar) btnPagar.disabled = false;
}
