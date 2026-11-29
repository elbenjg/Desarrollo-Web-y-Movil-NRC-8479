// Mi cuenta (P10): el cliente ve y corrige sus datos personales (S11, S12).
const CAMPOS_CUENTA = ["nombreCompleto", "telefono", "direccion", "comuna", "provincia", "region", "fechaNacimiento", "sexo"];

async function configurarMiCuenta() {
    const aviso = document.getElementById("aviso-cuenta");
    const form = document.getElementById("form-cuenta");
    if (!form || !exigirAcceso(aviso, "cliente")) return;

    try {
        const perfil = await llamarApi("GET", "/clients/me");
        document.getElementById("cuenta-correo").value = perfil.correo;
        document.getElementById("cuenta-run").value = perfil.run;
        CAMPOS_CUENTA.forEach((campo) => { document.getElementById("cuenta-" + campo).value = perfil[campo] ?? ""; });
        form.classList.remove("d-none");
    } catch (error) {
        alertaDeError(aviso, "No se pudo cargar tu cuenta: ", error);
        return;
    }

    form.addEventListener("submit", async (evento) => {
        evento.preventDefault();
        const datos = {};
        CAMPOS_CUENTA.forEach((campo) => { datos[campo] = document.getElementById("cuenta-" + campo).value.trim(); });
        if (CAMPOS_CUENTA.some((campo) => !datos[campo])) {
            mostrarAlerta(aviso, "warning", "Completa todos los campos.");
            return;
        }
        const boton = form.querySelector("button[type=submit]");
        boton.disabled = true;
        try {
            await llamarApi("PUT", "/clients/me", datos);
            mostrarAlerta(aviso, "success", "Tus datos quedaron guardados.");
        } catch (error) {
            alertaDeError(aviso, "No se pudieron guardar los cambios: ", error);
        } finally {
            boton.disabled = false;
        }
    });
}

document.addEventListener("DOMContentLoaded", configurarMiCuenta);
