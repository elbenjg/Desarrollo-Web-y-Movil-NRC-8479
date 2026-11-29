// Catálogo de productos disponibles, leído desde la API (S01) en vez de una lista local.
const LS_CARRITO = "fn_carrito";

let catalogo = [];

async function cargarCatalogo() {
    catalogo = await llamarApi("GET", "/products?available=true");
    return catalogo;
}

function obtenerProductos() {
    return catalogo;
}

function obtenerProductoPorId(id) {
    return catalogo.find((p) => p.id === Number(id));
}
