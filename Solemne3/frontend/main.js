// Arranque común de todas las páginas: cabecera según la sesión, carrito y formularios presentes en la página.
document.addEventListener("DOMContentLoaded", () => {
    actualizarEnlacesSesion();
    etiquetarTablasMoviles();
    actualizarBadgeCarrito();
    renderizarProductos();
    renderizarCarrito();
    configurarFormularioRegistro();
    configurarFormularioVerificacion();
    configurarFormularioLogin();
    configurarFormularioEnvio();
    configurarFormularioPago();
    configurarFormularioContacto();
});
