// Administración (P12): el admin mantiene clientes (S13 a S16) y crea usuarios y asigna perfiles (S29 a S31).
const ROLES = ["cliente", "admin", "dueno", "cajero", "despacho"];
const CAMPOS_CLIENTE = ["nombreCompleto", "telefono", "direccion", "comuna", "provincia", "region", "fechaNacimiento", "sexo"];
const POR_PAGINA_CLIENTES = 10;
let saltoClientes = 0;
let clienteEnEdicion = null;

function siNo(valor) {
    return valor ? "Sí" : "No";
}

async function cargarClientes(salto = saltoClientes) {
    saltoClientes = Math.max(0, salto);
    const estado = document.getElementById("estado-clientes");
    estado.textContent = "Cargando clientes…";
    try {
        const clientes = await llamarApi("GET", `/clients?skip=${saltoClientes}&limit=${POR_PAGINA_CLIENTES}`);
        document.getElementById("cuerpo-clientes").replaceChildren(...clientes.map(filaCliente));
        estado.textContent = clientes.length ? `Mostrando ${saltoClientes + 1} a ${saltoClientes + clientes.length}.` : "No hay clientes en esta página.";
        document.getElementById("clientes-anterior").disabled = saltoClientes === 0;
        document.getElementById("clientes-siguiente").disabled = clientes.length < POR_PAGINA_CLIENTES;
    } catch (error) {
        estado.textContent = `No se pudieron cargar los clientes: ${error.message} (ref. ${error.correlacion})`;
    }
}

function filaCliente(cliente) {
    const fila = document.createElement("tr");
    fila.dataset.cliente = cliente.user_id;
    const baja = botonAccion("Dar de baja", "btn-outline-danger", async () => {
        if (baja.dataset.confirmar !== "1") {
            baja.dataset.confirmar = "1";
            baja.textContent = "¿Confirmar?";
            setTimeout(() => { baja.dataset.confirmar = ""; baja.textContent = "Dar de baja"; }, 4000);
            return;
        }
        const aviso = document.getElementById("aviso-clientes");
        try {
            await llamarApi("DELETE", `/clients/${encodeURIComponent(cliente.user_id)}`);
            mostrarAlerta(aviso, "success", `Se dio de baja a ${cliente.nombreCompleto}.`);
            cargarClientes();
        } catch (error) {
            alertaDeError(aviso, "No se pudo dar de baja: ", error);
        }
    });
    baja.disabled = !cliente.activo;
    fila.append(
        celdaTabla(cliente.user_id),
        celdaTabla(cliente.nombreCompleto),
        celdaTabla(cliente.correo),
        celdaTabla(cliente.comuna),
        celdaTabla(siNo(cliente.email_verificado)),
        celdaTabla(siNo(cliente.activo)),
        celdaTabla(crearElemento("span")),
    );
    fila.lastChild.replaceChildren(botonAccion("Editar", "btn-outline-dark", () => editarCliente(cliente)), baja);
    return fila;
}

function editarCliente(cliente) {
    clienteEnEdicion = cliente.user_id;
    document.getElementById("titulo-cliente").textContent = `Editar ${cliente.user_id} (${cliente.correo})`;
    CAMPOS_CLIENTE.forEach((campo) => { document.getElementById("cliente-" + campo).value = cliente[campo] ?? ""; });
    document.getElementById("seccion-cliente").classList.remove("d-none");
}

async function guardarCliente(evento) {
    evento.preventDefault();
    const aviso = document.getElementById("aviso-clientes");
    const datos = {};
    CAMPOS_CLIENTE.forEach((campo) => { datos[campo] = document.getElementById("cliente-" + campo).value.trim(); });
    if (CAMPOS_CLIENTE.some((campo) => !datos[campo])) {
        mostrarAlerta(aviso, "warning", "Completa todos los campos del cliente.");
        return;
    }
    try {
        const actualizado = await llamarApi("PUT", `/clients/${encodeURIComponent(clienteEnEdicion)}`, datos);
        mostrarAlerta(aviso, "success", `Se guardaron los datos de ${actualizado.nombreCompleto}.`);
        document.getElementById("seccion-cliente").classList.add("d-none");
        cargarClientes();
    } catch (error) {
        alertaDeError(aviso, "No se pudo guardar el cliente: ", error);
    }
}

function selectorRol(seleccionado) {
    const selector = crearElemento("select", "form-select form-select-sm d-inline-block w-auto me-1");
    ROLES.forEach((rol) => {
        const opcion = crearElemento("option", "", rol);
        opcion.value = rol;
        opcion.selected = rol === seleccionado;
        selector.append(opcion);
    });
    return selector;
}

async function cargarUsuarios() {
    const estado = document.getElementById("estado-usuarios");
    estado.textContent = "Cargando usuarios…";
    try {
        const usuarios = await llamarApi("GET", "/admin/users");
        document.getElementById("cuerpo-usuarios").replaceChildren(...usuarios.map(filaUsuario));
        estado.textContent = `${usuarios.length} usuarios.`;
    } catch (error) {
        estado.textContent = `No se pudieron cargar los usuarios: ${error.message} (ref. ${error.correlacion})`;
    }
}

function filaUsuario(usuario) {
    const fila = document.createElement("tr");
    fila.dataset.usuario = usuario.user_id;
    const rol = selectorRol(usuario.roles[0]);
    rol.setAttribute("aria-label", `Rol de ${usuario.email}`);
    const activo = document.createElement("input");
    activo.type = "checkbox";
    activo.className = "form-check-input me-2";
    activo.checked = usuario.activo;
    activo.setAttribute("aria-label", `${usuario.email} activo`);
    const guardar = botonAccion("Guardar", "btn-outline-dark", async () => {
        const aviso = document.getElementById("aviso-usuarios");
        try {
            const cambiado = await llamarApi("PUT", `/admin/users/${encodeURIComponent(usuario.user_id)}`, { roles: [rol.value], activo: activo.checked });
            mostrarAlerta(aviso, "success", `${cambiado.email} quedó con el perfil ${cambiado.roles.join(", ")}${cambiado.activo ? "" : " (deshabilitado)"}.`);
            cargarUsuarios();
        } catch (error) {
            alertaDeError(aviso, "No se pudo cambiar el perfil: ", error);
        }
    });
    const controles = crearElemento("span");
    controles.append(rol, activo, guardar);
    fila.append(celdaTabla(usuario.user_id), celdaTabla(usuario.email), celdaTabla(usuario.roles.join(", ")),
        celdaTabla(siNo(usuario.activo)), celdaTabla(controles));
    return fila;
}

async function crearUsuario(evento) {
    evento.preventDefault();
    const aviso = document.getElementById("aviso-usuarios");
    const email = document.getElementById("usuario-email").value.trim();
    const password = document.getElementById("usuario-clave").value;
    const rol = document.getElementById("usuario-rol").value;
    if (!validarCorreo(email) || password.length < 6) {
        mostrarAlerta(aviso, "warning", "Ingresa un correo válido y una clave de al menos 6 caracteres.");
        return;
    }
    try {
        const creado = await llamarApi("POST", "/admin/users", { email, password, roles: [rol] });
        mostrarAlerta(aviso, "success", `Se creó ${creado.email} (${creado.user_id}) con el perfil ${creado.roles.join(", ")}.`);
        evento.target.reset();
        cargarUsuarios();
    } catch (error) {
        alertaDeError(aviso, "No se pudo crear el usuario: ", error);
    }
}

function configurarAdministracion() {
    const aviso = document.getElementById("aviso-administracion");
    if (!aviso || !exigirAcceso(aviso, "admin")) return;
    document.getElementById("contenido-administracion").classList.remove("d-none");
    const selectorNuevo = document.getElementById("usuario-rol");
    ROLES.forEach((rol) => {
        const opcion = crearElemento("option", "", rol);
        opcion.value = rol;
        selectorNuevo.append(opcion);
    });
    document.getElementById("form-cliente").addEventListener("submit", guardarCliente);
    document.getElementById("cancelar-cliente").addEventListener("click", () => document.getElementById("seccion-cliente").classList.add("d-none"));
    document.getElementById("form-usuario").addEventListener("submit", crearUsuario);
    document.getElementById("clientes-anterior").addEventListener("click", () => cargarClientes(saltoClientes - POR_PAGINA_CLIENTES));
    document.getElementById("clientes-siguiente").addEventListener("click", () => cargarClientes(saltoClientes + POR_PAGINA_CLIENTES));
    cargarClientes(0);
    cargarUsuarios();
}

document.addEventListener("DOMContentLoaded", configurarAdministracion);
