// Formularios del sitio conectados al API Gateway: registro, verificación de correo, inicio de sesión, envío, pago y contacto.
const CLAVE_ENVIO = "fn_envio";
const CLAVE_REGISTRO = "fn_registro";

function configurarFormularioRegistro() {
    const form = document.getElementById("form-registro");
    if (!form) return;

    const inputRun = document.getElementById("input-run");
    if (inputRun) inputRun.addEventListener("input", () => formatearRutMientrasEscribe(inputRun));
    const general = document.getElementById("error-general");
    const boton = form.querySelector("button[type=submit]");

    form.addEventListener("submit", async (evento) => {
        evento.preventDefault();
        [
            ["input-nombre", "error-nombre"], ["input-run", "error-run"], ["input-direccion", "error-direccion"],
            ["input-comuna", "error-comuna"], ["input-region", "error-region"], ["input-provincia", "error-provincia"],
            ["input-nacimiento", "error-nacimiento"], ["input-sexo", "error-sexo"], ["input-correo", "error-correo"],
            ["input-telefono", "error-telefono"], ["input-clave", "error-clave"], ["input-clave2", "error-clave2"]
        ].forEach(([i, e]) => limpiarError(i, e));
        general.classList.remove("mostrar");

        const datos = {
            nombreCompleto: document.getElementById("input-nombre").value.trim(),
            run: document.getElementById("input-run").value.trim(),
            direccion: document.getElementById("input-direccion").value.trim(),
            comuna: document.getElementById("input-comuna").value.trim(),
            region: document.getElementById("input-region").value.trim(),
            provincia: document.getElementById("input-provincia").value.trim(),
            fechaNacimiento: document.getElementById("input-nacimiento").value,
            sexo: document.getElementById("input-sexo").value,
            correo: document.getElementById("input-correo").value.trim(),
            telefono: document.getElementById("input-telefono").value.trim(),
            clave: document.getElementById("input-clave").value,
        };
        const clave2 = document.getElementById("input-clave2").value;

        let valido = true;
        if (!datos.nombreCompleto) { mostrarError("input-nombre", "error-nombre", "Ingresa tu nombre completo."); valido = false; }
        if (!validarRut(datos.run)) { mostrarError("input-run", "error-run", "RUT inválido. Formato: 12.345.678-5."); valido = false; }
        if (!datos.direccion) { mostrarError("input-direccion", "error-direccion", "Ingresa tu dirección."); valido = false; }
        if (!datos.comuna) { mostrarError("input-comuna", "error-comuna", "Ingresa tu comuna."); valido = false; }
        if (!datos.region) { mostrarError("input-region", "error-region", "Ingresa tu región."); valido = false; }
        if (!datos.provincia) { mostrarError("input-provincia", "error-provincia", "Ingresa tu provincia."); valido = false; }
        if (!datos.fechaNacimiento) { mostrarError("input-nacimiento", "error-nacimiento", "Ingresa tu fecha de nacimiento."); valido = false; }
        if (!datos.sexo) { mostrarError("input-sexo", "error-sexo", "Selecciona una opción."); valido = false; }
        if (!validarCorreo(datos.correo)) { mostrarError("input-correo", "error-correo", "Ingresa un correo válido."); valido = false; }
        if (!datos.telefono) { mostrarError("input-telefono", "error-telefono", "Ingresa tu número telefónico."); valido = false; }
        if (!datos.clave || datos.clave.length < 6) { mostrarError("input-clave", "error-clave", "La contraseña debe tener al menos 6 caracteres."); valido = false; }
        if (datos.clave !== clave2) { mostrarError("input-clave2", "error-clave2", "Las contraseñas no coinciden."); valido = false; }
        if (!valido) return;

        boton.disabled = true;
        try {
            const creado = await llamarApi("POST", "/clients", datos);
            if (tieneRol("admin")) {
                form.reset();
                general.textContent = `Cliente registrado: ${creado.correo} (${creado.user_id}).`;
                general.classList.add("mostrar", "text-success");
                return;
            }
            sessionStorage.setItem(CLAVE_REGISTRO, creado.correo);
            location.href = "verificar_correo.html";
        } catch (error) {
            general.classList.remove("text-success");
            general.textContent = error.message;
            general.classList.add("mostrar");
        } finally {
            boton.disabled = false;
        }
    });
}

function configurarFormularioVerificacion() {
    const form = document.getElementById("form-verificacion");
    if (!form) return;
    const aviso = document.getElementById("aviso-verificacion");
    const correo = sessionStorage.getItem(CLAVE_REGISTRO);
    if (correo) mostrarAlerta(aviso, "info", `Te enviamos un código de verificación a ${correo}. Pégalo aquí para activar tu cuenta.`);
    const boton = form.querySelector("button[type=submit]");

    form.addEventListener("submit", async (evento) => {
        evento.preventDefault();
        const codigo = document.getElementById("input-codigo").value.trim();
        if (codigo.length < 10) {
            mostrarAlerta(aviso, "warning", "Ingresa el código completo que recibiste por correo.");
            return;
        }
        boton.disabled = true;
        try {
            await llamarApi("POST", "/clients/verify-email", { token: codigo });
            sessionStorage.removeItem(CLAVE_REGISTRO);
            form.reset();
            aviso.className = "alert alert-success";
            aviso.replaceChildren("Tu correo quedó verificado. Ya puedes ", crearEnlace("iniciar_sesion.html", "iniciar sesión"), ".");
        } catch (error) {
            mostrarAlerta(aviso, "danger", error.estado === 400 ? "El código no es válido o ya se usó." : error.message);
        } finally {
            boton.disabled = false;
        }
    });
}

function configurarFormularioLogin() {
    const form = document.getElementById("form-login");
    if (!form) return;
    const general = document.getElementById("error-login-general");
    const boton = form.querySelector("button[type=submit]");
    const parametros = new URLSearchParams(location.search);
    if (parametros.has("expirada")) {
        general.textContent = "Tu sesión expiró. Inicia sesión de nuevo.";
        general.classList.add("mostrar");
    } else if (parametros.has("volver")) {
        general.textContent = "Inicia sesión para continuar.";
        general.classList.add("mostrar");
    }

    form.addEventListener("submit", async (evento) => {
        evento.preventDefault();
        limpiarError("input-login-correo", "error-login-correo");
        limpiarError("input-login-clave", "error-login-clave");
        general.classList.remove("mostrar");

        const correo = document.getElementById("input-login-correo").value.trim();
        const clave = document.getElementById("input-login-clave").value;
        let valido = true;
        if (!validarCorreo(correo)) { mostrarError("input-login-correo", "error-login-correo", "Ingresa un correo válido."); valido = false; }
        if (!clave) { mostrarError("input-login-clave", "error-login-clave", "Ingresa tu contraseña."); valido = false; }
        if (!valido) return;

        boton.disabled = true;
        try {
            const datos = await llamarApi("POST", "/auth/login", { email: correo, password: clave });
            guardarSesion(datos, correo);
            location.href = destinoTrasLogin();
        } catch (error) {
            general.textContent = error.estado === 401 ? "Correo o contraseña incorrectos." : error.message;
            general.classList.add("mostrar");
        } finally {
            boton.disabled = false;
        }
    });
}

function configurarFormularioEnvio() {
    const form = document.getElementById("form-envio");
    const btnPagar = document.getElementById("btn-pasar-pago");
    if (!form || !btnPagar) return;
    const aviso = document.getElementById("aviso-carrito");
    const campos = ["comuna", "direccion", "region", "provincia"];

    try {
        const guardado = JSON.parse(sessionStorage.getItem(CLAVE_ENVIO));
        if (guardado) campos.forEach((c) => { document.getElementById("input-envio-" + c).value = guardado[c] || ""; });
    } catch (e) { }

    btnPagar.addEventListener("click", async () => {
        if (obtenerCarrito().length === 0) return;
        campos.forEach((c) => limpiarError("input-envio-" + c, "error-envio-" + c));

        const envio = {};
        let valido = true;
        campos.forEach((c) => {
            envio[c] = document.getElementById("input-envio-" + c).value.trim();
            if (!envio[c]) {
                mostrarError("input-envio-" + c, "error-envio-" + c, "Este campo es obligatorio.");
                valido = false;
            }
        });
        if (!valido) return;

        sessionStorage.setItem(CLAVE_ENVIO, JSON.stringify(envio));
        if (!obtenerSesion()) {
            location.href = "iniciar_sesion.html?volver=carrito.html";
            return;
        }
        if (!tieneRol("cliente")) {
            mostrarAlerta(aviso, "warning", "Solo una cuenta de cliente puede comprar en línea.");
            return;
        }

        btnPagar.disabled = true;
        try {
            const items = obtenerCarrito().map((i) => ({ product_id: i.id, cantidad: i.cantidad }));
            const pedido = await llamarApi("POST", "/orders", { items, envio });
            vaciarCarrito();
            sessionStorage.removeItem(CLAVE_ENVIO);
            location.href = `pago.html?pedido=${encodeURIComponent(pedido.id)}`;
        } catch (error) {
            alertaDeError(aviso, "No se pudo crear el pedido: ", error);
            btnPagar.disabled = false;
        }
    });
}

async function configurarFormularioPago() {
    const form = document.getElementById("form-pago");
    if (!form) return;
    const aviso = document.getElementById("aviso-pago");
    const estadoPago = document.getElementById("estado-pago");
    const resumen = document.getElementById("resumen-pago");
    const boton = document.getElementById("btn-confirmar-pago");
    const idPedido = new URLSearchParams(location.search).get("pedido");

    form.classList.add("d-none");
    if (!exigirAcceso(aviso, "cliente")) return;
    if (!idPedido) {
        aviso.className = "alert alert-warning";
        aviso.replaceChildren("No hay un pedido para pagar. ", crearEnlace("carrito.html", "Volver al carrito"));
        return;
    }

    let pedido;
    try {
        pedido = await llamarApi("GET", `/orders/${encodeURIComponent(idPedido)}`);
    } catch (error) {
        alertaDeError(aviso, "No se pudo cargar el pedido: ", error);
        return;
    }
    resumen.replaceChildren(
        crearElemento("div", "fw-bold mb-2", `Pedido ${pedido.id}`),
        ...pedido.items.map((i) => {
            const linea = crearElemento("div", "d-flex justify-content-between");
            linea.append(crearElemento("span", "", `${i.nombre} x${i.cantidad}`), crearElemento("span", "", formatoCLP(i.subtotal)));
            return linea;
        }),
        document.createElement("hr"),
    );
    const total = crearElemento("div", "d-flex justify-content-between fs-5 fw-bold");
    total.append(crearElemento("span", "", "Total"), crearElemento("span", "", formatoCLP(pedido.total)));
    resumen.append(total);

    if (pedido.estado !== "PENDIENTE_PAGO") {
        aviso.className = "alert alert-info";
        aviso.replaceChildren(`Este pedido está en estado ${pedido.estado}. `, crearEnlace("mis_pedidos.html", "Ver mis pedidos"));
        return;
    }
    form.classList.remove("d-none");

    form.addEventListener("submit", async (evento) => {
        evento.preventDefault();
        const metodo = form.querySelector('input[name="metodo-pago"]:checked');
        const errorMetodo = document.getElementById("error-metodo-pago");
        if (!metodo) {
            errorMetodo.classList.add("mostrar");
            return;
        }
        errorMetodo.classList.remove("mostrar");
        boton.disabled = true;
        try {
            const pago = await llamarApi("POST", "/payments", { order_id: pedido.id, metodo: metodo.value });
            mostrarAlerta(estadoPago, "info",
                `Pago iniciado con ${pago.metodo} (referencia ${pago.provider_ref}). Esperando la confirmación del proveedor de pagos… ` +
                `Entorno de prueba: el proveedor es simulado, confírmalo con py scripts\\simular_pago.py ${pago.provider_ref} ${pago.monto}`);
            estadoPago.dataset.pago = pago.id;
            estadoPago.dataset.referencia = pago.provider_ref;
            await esperarConfirmacionPago(pago, estadoPago, boton, form);
        } catch (error) {
            alertaDeError(estadoPago, "No se pudo iniciar el pago: ", error);
            boton.disabled = false;
        }
    });
}

async function esperarConfirmacionPago(pago, estadoPago, boton, form) {
    for (let intento = 0; intento < 90; intento++) {
        await new Promise((r) => setTimeout(r, 2000));
        let actual;
        try {
            actual = await llamarApi("GET", `/payments/${encodeURIComponent(pago.id)}`);
        } catch (error) {
            continue;
        }
        if (actual.estado === "APROBADO") {
            form.classList.add("d-none");
            estadoPago.className = "alert alert-success";
            estadoPago.replaceChildren(`Pago aprobado. Tu pedido ${pago.order_id} quedó pagado. `, crearEnlace("mis_pedidos.html", "Ver mis pedidos"));
            return;
        }
        if (actual.estado === "RECHAZADO") {
            mostrarAlerta(estadoPago, "danger", "El proveedor rechazó el pago. Puedes intentarlo de nuevo con otro medio.");
            boton.disabled = false;
            return;
        }
    }
    estadoPago.className = "alert alert-warning";
    estadoPago.replaceChildren("Aún no llega la confirmación del proveedor. Revisa el estado en ", crearEnlace("mis_pedidos.html", "Mis pedidos"), ".");
}

function configurarFormularioContacto() {
    const form = document.getElementById("form-contacto");
    if (!form) return;
    const confirmacion = document.getElementById("confirmacion-contacto");
    const boton = form.querySelector("button[type=submit]");
    form.addEventListener("submit", async (evento) => {
        evento.preventDefault();
        const datos = {
            nombre: document.getElementById("input-contacto-nombre").value.trim(),
            correo: document.getElementById("input-contacto-correo").value.trim(),
            asunto: document.getElementById("input-contacto-asunto").value.trim(),
            mensaje: document.getElementById("input-contacto-mensaje").value.trim(),
        };
        if (!datos.nombre || !datos.asunto || !datos.mensaje || !validarCorreo(datos.correo)) {
            mostrarAlerta(confirmacion, "warning", "Completa todos los campos con un correo válido.");
            return;
        }
        boton.disabled = true;
        try {
            const respuesta = await llamarApi("POST", "/contact", datos);
            form.reset();
            mostrarAlerta(confirmacion, "success", `¡Gracias ${datos.nombre}! ${respuesta.mensaje}.`);
        } catch (error) {
            alertaDeError(confirmacion, "No se pudo enviar el mensaje: ", error);
        } finally {
            boton.disabled = false;
        }
    });
}
