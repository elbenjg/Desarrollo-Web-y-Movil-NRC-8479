# Etapa 2. Criterios de aceptación y protocolo de pruebas

Versión del protocolo: **v1 (27-11-2026)**. Lo revisamos entre los dos y lo registramos en git antes de la primera ejecución formal (RUN01), y no tuvo cambios después. Los dos ajustes que hubo, el rediseño de P10 y la nueva P33, se hicieron durante los ensayos, antes de congelarlo (incidencia I-03). Este documento se genera desde `tests/e2e/plan.py`, el mismo archivo que usa el script de las pruebas, para que el protocolo y lo que se ejecuta no se separen.

## Criterios de aceptación

| Criterio | Flujo | Requisito | Qué se acepta |
|---|---|---|---|
| CA01 | F01 | RF12 | Con credenciales válidas la interfaz guarda la sesión y lleva a la página del rol (admin y dueño al inventario, cliente al inicio); con credenciales inválidas muestra "Correo o contraseña incorrectos.", no guarda sesión y S07 responde 401; tras varios intentos fallidos el gateway responde 429. |
| CA02 | F02 | RF7, RF10 | El admin agrega, edita, cambia stock y disponibilidad y elimina productos; cada cambio se ve en la interfaz y queda en fn_inventory.products. El dueño solo cambia stock y disponibilidad: el resto responde 403 y no cambia datos. Un stock fuera de 0 a 100.000 se rechaza sin llamar al servidor. Si inventory no responde, la pantalla muestra un error con su referencia y se recupera cuando el servicio vuelve. |
| CA03 | F03 | RF1, RF7 | La carta muestra exactamente los productos con disponible=true que entrega S01, con el mismo nombre y precio; un producto marcado como no disponible deja de aparecer al recargar. |
| CA04 | F04 | RF1 | Con sesión de cliente, el carrito crea un pedido PENDIENTE_PAGO con los ítems elegidos y el total calculado por el servidor, y descuenta el stock. El carrito no deja pedir más de 50 unidades de un producto (el máximo que acepta S18). Si no hay stock suficiente, la interfaz muestra el rechazo y no se crea pedido ni cambia el stock. |
| CA05 | F05 | RF2, RF14 | Al pagar queda un pago PENDIENTE; cuando el proveedor (doble de prueba) confirma, la pantalla muestra "Pago aprobado" y el pedido queda PAGADO. Un aviso repetido no produce un segundo efecto. |
| CA06 | F06 | RF1, RF3 | Mis pedidos lista solo los pedidos propios y su detalle (GraphQL) coincide con orders y payments. Un pedido ajeno se deniega sin revelar datos. Si inventory falla, el detalle avisa que la información está incompleta. Una consulta que excede el límite de profundidad se rechaza. |
| CA07 | F07 | RF3 | El cliente anula un pedido pendiente o pagado con un motivo de al menos 5 caracteres: queda ANULADO con el motivo y el stock vuelve. Un motivo inválido se rechaza sin cambios. |
| CA08 | F08 | RF5, RF6, RF11 | El registro crea un cliente no verificado y envía un código (bandeja de prueba); con el código correcto queda verificado y puede iniciar sesión. Un RUT inválido, un código inválido o un inicio de sesión sin verificar se rechazan. |
| CA09 | F09 | RF5 | El cliente ve sus datos y un cambio guardado persiste en una nueva sesión y en fn_clients.clients. Sin sesión la página pide iniciar sesión; con la sesión revocada en el servidor, la siguiente acción vuelve al login. |
| CA10 | F10 | RF15 | El formulario de contacto muestra la confirmación del servidor y el mensaje queda en fn_clients.contact_messages; un correo inválido se rechaza en la interfaz. |
| CA11 | F11 | RF6, RF10 | El admin lista clientes, edita uno (persiste) y lo da de baja: queda activo=false y esa cuenta ya no puede iniciar sesión. |
| CA12 | F12 | RF10, RF12 | El admin crea un usuario con un perfil y luego lo cambia; el usuario entra y ve la página de su nuevo perfil. Un cliente no puede usar la administración: la página indica que no tiene permiso y la API responde 403. |
| CA13 | F13 | RF13, RF2 | El panel de despacho lista los pedidos pagados en orden de llegada, avanza su estado según las transiciones válidas y muestra en vivo, en menos de 5 s, los eventos de pedidos; si orders se reinicia, el panel se reconecta y sigue recibiendo eventos. |
| CA14 | F14 | RF4, RF8 | El cajero emite la boleta de un pedido pagado (neto + IVA = total); emitirla otra vez devuelve la misma boleta (mismo número) y el cliente la ve en Mis pedidos. |
| CA15 | F15 | RF9 | El dueño ve el reporte del período con el total y el detalle por producto de las ventas pagadas y la frescura de los datos; un rol sin permiso recibe el rechazo. |

## Escenarios de los recorridos críticos

Cada recorrido crítico tiene al menos un escenario exitoso, uno de rechazo o fallo y uno de límite o recuperación:

| Recorrido | Éxito | Rechazo o fallo | Límite o recuperación | Por qué representan riesgos del caso |
|---|---|---|---|---|
| RC1 Compra | P08, P09, P11, P13 | P14 | P10, P12, P15, P33 | Un error vende sin stock, cobra dos veces, muestra datos de otro cliente o presenta como completa información parcial |
| RC2 Inventario | P03, P04 | P05 | P06, P07 | Un error deja precios o stock incorrectos, permite que un rol cambie lo que no debe o deja la pantalla rota sin aviso |
| RC3 Registro y perfil | P01, P19, P21 | P02, P20 | P22 | Un error crea cuentas con datos inválidos, deja entrar sin verificar o mantiene una sesión revocada |

## Cómo se comprueban los datos

Además de la pantalla, cada prueba que cambia datos se verifica de forma independiente: con una consulta directa a MongoDB del entorno de prueba (puerto 27018) y, cuando aplica, con una lectura autorizada posterior por la API. La llamada de la pantalla, los logs de cada contenedor y la lectura en la base se unen por el identificador de correlación (`X-Correlation-Id`) que el frontend genera en cada solicitud.

## Rendimiento

No se evalúa rendimiento en esta unidad, así que no se sacan conclusiones de rendimiento. La única medida de tiempo es la frescura de los eventos en vivo del panel de despacho (CA13, menos de 5 s), que es parte del comportamiento esperado del flujo y no una prueba de carga. La prueba de carga de la Unidad 2 (`tests/carga.py`) se mantiene como referencia.

## Ejecuciones previstas

- Todas las pruebas automatizadas una vez en escritorio (1366 x 768).
- Las pruebas de los recorridos críticos en al menos dos ejecuciones independientes más, cada una desde el estado inicial (`docker compose down -v` y `up`): al menos una en escritorio y una en móvil (390 x 844, emulación de Chrome).
- Una prueba que no se pueda ejecutar se registra como bloqueada o no ejecutada, con su motivo.
- Resultados intermitentes: si una prueba aprueba en una ejecución y falla en otra de la misma versión, se reporta como intermitente y no cuenta como aprobada en el indicador de aprobación.

## Fichas de prueba

### P01. Inicio de sesión correcto lleva a la página del rol

**Identificación:** flujo F01, criterio CA01, escenario Éxito, recorrido crítico RC3.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Estado inicial; sin sesión.

**Procedimiento:**

1. Iniciar sesión con admin@frionatural.cl / Demo1234.
2. Cerrar sesión.
3. Iniciar sesión con ana@correo.cl / Demo1234.

**Resultado esperado:**

- admin llega a inventario.html y la cabecera muestra su correo y los enlaces de su rol.
- ana llega a index.html con los enlaces Mis pedidos y Mi cuenta.
- S07 responde 200 en ambos casos.

**Verificación:** Captura de cada destino; solicitudes S07 con su identificador de correlación; log de auth con login correcto.

**Restauración:** No cambia datos (solo crea sesiones).

### P02. Clave incorrecta no abre sesión

**Identificación:** flujo F01, criterio CA01, escenario Rechazo, recorrido crítico RC3.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Estado inicial; sin sesión.

**Procedimiento:**

1. Iniciar sesión con ana@correo.cl y la clave clave-mala.

**Resultado esperado:**

- La interfaz muestra "Correo o contraseña incorrectos."
- S07 responde 401.
- No queda sesión en el navegador.

**Verificación:** Captura del mensaje; solicitud S07 401; lectura de sessionStorage; log de auth con login rechazado.

**Restauración:** No cambia datos.

### P03. El admin cambia stock y disponibilidad y el cambio persiste

**Identificación:** flujo F02, criterio CA02, escenario Éxito, recorrido crítico RC2.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de admin; producto 2 con stock 50 y disponible.

**Procedimiento:**

1. En inventario.html cambiar el stock del producto 2 a 37 y desmarcar Disponible.
2. Guardar.
3. Recargar la página.

**Resultado esperado:**

- Aviso "Se actualizó …".
- S05 responde 200.
- Tras recargar, la fila muestra 37 y no disponible.
- fn_inventory.products tiene stock 37 y disponible=false para el producto 2.

**Verificación:** Capturas antes y después de recargar; solicitud S05 con cid; logs de gateway, auth e inventory con ese cid; consulta a MongoDB.

**Restauración:** Volver el producto 2 a stock 50 y disponible desde la misma pantalla.

### P04. El admin agrega, edita y elimina un producto

**Identificación:** flujo F02, criterio CA02, escenario Éxito, recorrido crítico RC2.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de admin.

**Procedimiento:**

1. Agregar Cono Menta (Conos Clásicos, 3900, stock 10).
2. Editarlo a precio 4100.
3. Eliminarlo (dos clics).

**Resultado esperado:**

- Avisos de agregado, guardado y eliminado.
- S03 201, S04 200, S06 204.
- En MongoDB el producto existe con precio 4100 antes de eliminarlo y no existe después.

**Verificación:** Capturas de cada aviso; solicitudes con cid; consultas a MongoDB después de editar y de eliminar.

**Restauración:** El producto creado queda eliminado al final de la prueba.

### P05. El dueño no puede crear productos

**Identificación:** flujo F02, criterio CA02, escenario Rechazo, recorrido crítico RC2.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de dueño.

**Procedimiento:**

1. Abrir inventario.html.
2. Desde la consola, llamar llamarApi("POST", "/products", {...}).

**Resultado esperado:**

- La pantalla no muestra el formulario de productos.
- S03 responde 403 "Rol sin permiso para esta operación".
- No se crea ningún producto en MongoDB.

**Verificación:** Captura; solicitud 403 con cid; log del gateway con la ruta denegada; conteo de productos en MongoDB.

**Restauración:** No cambia datos.

### P06. Un stock negativo se rechaza en la interfaz

**Identificación:** flujo F02, criterio CA02, escenario Límite, recorrido crítico RC2.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de admin.

**Procedimiento:**

1. Escribir -3 en el stock del producto 3 y Guardar.

**Resultado esperado:**

- Aviso "El stock de … debe ser un número entero entre 0 y 100.000."
- No se envía ninguna solicitud S05.
- El stock del producto 3 no cambia en MongoDB.

**Verificación:** Captura del aviso; registro de red sin S05; consulta a MongoDB.

**Restauración:** No cambia datos.

### P07. Con inventory caído la pantalla avisa y se recupera

**Identificación:** flujo F02, criterio CA02, escenario Recuperación, recorrido crítico RC2.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de admin; se detiene el contenedor inventory.

**Procedimiento:**

1. Recargar inventario.html con inventory detenido.
2. Volver a iniciar inventory.
3. Recargar.

**Resultado esperado:**

- Mensaje "No se pudo cargar el inventario: Error al comunicarse con el servicio (ref. …)" con el cid de la solicitud.
- El gateway responde 502.
- Al volver el servicio, la tabla muestra los productos.

**Verificación:** Capturas del error y de la recuperación; solicitud 502 con cid; log del gateway.

**Restauración:** El contenedor inventory queda iniciado.

### P08. La carta muestra lo que entrega la API

**Identificación:** flujo F03, criterio CA03, escenario Éxito, recorrido crítico RC1.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Estado inicial; el admin marca el producto 6 como no disponible.

**Procedimiento:**

1. Abrir pedidos_online.html sin sesión.
2. Comparar con S01.
3. El admin marca el producto 6 como no disponible.
4. Recargar la carta.

**Resultado esperado:**

- Los productos y precios de la carta son los de S01 con disponible=true.
- Tras el cambio, el producto 6 no aparece.

**Verificación:** Capturas antes y después; respuesta de S01; consulta a MongoDB.

**Restauración:** Volver el producto 6 a disponible.

### P09. El cliente crea un pedido desde el carrito

**Identificación:** flujo F04, criterio CA04, escenario Éxito, recorrido crítico RC1.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de ana; productos 1 (x2) y 3 (x1) en el carrito.

**Procedimiento:**

1. En carrito.html completar el envío y presionar Pasar al pago.

**Resultado esperado:**

- S18 responde 201 y la página pasa a pago.html?pedido=PED-…
- El pedido queda PENDIENTE_PAGO con total 12.200 calculado por el servidor.
- El stock de los productos 1 y 3 baja en 2 y 1.

**Verificación:** Capturas; solicitud S18 con cid; logs de gateway, orders e inventory; consulta a MongoDB de pedido y stock.

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P10. Un pedido sin stock suficiente se rechaza

**Identificación:** flujo F04, criterio CA04, escenario Límite, recorrido crítico RC1.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de ana; el admin deja el producto 5 con stock 3 (preparación por la API); 5 unidades del producto 5 en el carrito.

**Procedimiento:**

1. En carrito.html completar el envío y presionar Pasar al pago.

**Resultado esperado:**

- Mensaje "No se pudo crear el pedido: Producto 5 sin stock o no disponible (ref. …)".
- S18 responde 409.
- No se crea pedido y el stock del producto 5 sigue en 3.

**Verificación:** Captura; solicitud 409 con cid; conteo de pedidos y stock en MongoDB.

**Restauración:** Volver el stock del producto 5 a 50 y vaciar el carrito.

### P33. El carrito no deja pedir más de 50 unidades de un producto

**Identificación:** flujo F04, criterio CA04, escenario Límite, recorrido crítico RC1.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de ana; 1 unidad del producto 1 en el carrito.

**Procedimiento:**

1. En carrito.html escribir 60 en la cantidad del producto 1.

**Resultado esperado:**

- La cantidad queda en 50 y aparece el aviso "Puedes pedir hasta 50 unidades de un producto."
- No se envía ninguna solicitud al servidor.

**Verificación:** Captura; registro de red; contenido del carrito en el navegador.

**Restauración:** Vaciar el carrito.

### P11. El pago aprobado deja el pedido pagado

**Identificación:** flujo F05, criterio CA05, escenario Éxito, recorrido crítico RC1.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Pedido de P09 en PENDIENTE_PAGO; sesión de ana.

**Procedimiento:**

1. En pago.html elegir Webpay y confirmar.
2. El proveedor de prueba envía el aviso APROBADO firmado.
3. Esperar la pantalla.

**Resultado esperado:**

- S26 201 con estado PENDIENTE y referencia SBX-…
- La pantalla muestra "Pago aprobado. Tu pedido … quedó pagado."
- En MongoDB el pago queda APROBADO y el pedido PAGADO.

**Verificación:** Capturas; solicitudes S26 y S27 con cid; respuesta del aviso; logs de payments y orders; consulta a MongoDB.

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P12. Un aviso de pago repetido no produce un segundo efecto

**Identificación:** flujo F05, criterio CA05, escenario Límite, recorrido crítico RC1.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Pago aprobado de P11.

**Procedimiento:**

1. El proveedor de prueba reenvía el mismo aviso (mismo event_id).

**Resultado esperado:**

- S28 responde {"procesado": false, "duplicado": true}.
- En MongoDB hay un solo pago para el pedido y su historial tiene un solo paso a PAGADO.

**Verificación:** Respuesta del reenvío; consulta a MongoDB del pago y del historial del pedido.

**Restauración:** No cambia datos.

### P13. Mis pedidos coincide con el backend

**Identificación:** flujo F06, criterio CA06, escenario Éxito, recorrido crítico RC1.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Pedido pagado de P11; sesión de ana.

**Procedimiento:**

1. Abrir mis_pedidos.html.
2. Ver el detalle del pedido.

**Resultado esperado:**

- La lista muestra el pedido con su estado y total.
- El detalle (G01) muestra ítems con categoría, pago Webpay APROBADO y envío.
- Los valores coinciden con S20 y con MongoDB.

**Verificación:** Capturas; solicitudes GraphQL con cid; logs de graphql, orders, inventory y payments; comparación con S20 y MongoDB.

**Restauración:** No cambia datos.

### P14. Un cliente no puede ver el pedido de otro

**Identificación:** flujo F06, criterio CA06, escenario Rechazo, recorrido crítico RC1.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Pedido de ana; sesión de pedro@correo.cl.

**Procedimiento:**

1. Abrir mis_pedidos.html como pedro.
2. Forzar desde la consola verDetalle(<pedido de ana>).

**Resultado esperado:**

- La lista de pedro no incluye el pedido de ana.
- El detalle muestra un error y no muestra ítems, pagos ni envío.
- S20 directo responde 404.

**Verificación:** Captura; respuestas GraphQL y S20 sin datos del pedido; logs de graphql y orders.

**Restauración:** No cambia datos.

### P15. Con inventory caído el detalle avisa que está incompleto

**Identificación:** flujo F06, criterio CA06, escenario Recuperación, recorrido crítico RC1.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Pedido pagado; sesión de ana; se detiene inventory.

**Procedimiento:**

1. Ver el detalle del pedido con inventory detenido.
2. Iniciar inventory y volver a ver el detalle.

**Resultado esperado:**

- Aviso "Parte de la información no está disponible…" y categoría "No disponible"; pagos y envío sí aparecen.
- La respuesta GraphQL trae errors con código SERVICE_UNAVAILABLE.
- Al volver el servicio, el detalle sale completo y sin aviso.

**Verificación:** Capturas de ambos estados; respuestas GraphQL; logs de graphql.

**Restauración:** El contenedor inventory queda iniciado.

### P16. GraphQL rechaza una consulta demasiado profunda

**Identificación:** flujo F06, criterio CA06, escenario Límite.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de ana.

**Procedimiento:**

1. Enviar desde la consola una consulta con 6 niveles de anidación (el límite es 5).

**Resultado esperado:**

- La respuesta trae el error "Consulta demasiado profunda (máximo 5)" y no trae datos.

**Verificación:** Respuesta GraphQL con cid; log de graphql.

**Restauración:** No cambia datos.

### P17. El cliente anula un pedido pendiente y el stock vuelve

**Identificación:** flujo F07, criterio CA07, escenario Éxito.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de ana; nuevo pedido PENDIENTE_PAGO con el producto 4 (x2).

**Procedimiento:**

1. En Mis pedidos abrir el detalle.
2. Anular con el motivo Me equivoqué de sabor.

**Resultado esperado:**

- Aviso "El pedido … quedó anulado."
- S21 200.
- En MongoDB el pedido queda ANULADO con el motivo y el stock del producto 4 vuelve al valor anterior.

**Verificación:** Capturas; solicitud S21 con cid; consultas a MongoDB antes y después.

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P18. Un motivo de anulación demasiado corto se rechaza

**Identificación:** flujo F07, criterio CA07, escenario Rechazo.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de ana; pedido PENDIENTE_PAGO.

**Procedimiento:**

1. Intentar anular con el motivo no.

**Resultado esperado:**

- Aviso "Escribe un motivo de al menos 5 caracteres."
- No se envía S21 y el pedido sigue PENDIENTE_PAGO.

**Verificación:** Captura; registro de red sin S21; consulta a MongoDB.

**Restauración:** No cambia datos.

### P19. Registro, verificación del correo e inicio de sesión

**Identificación:** flujo F08, criterio CA08, escenario Éxito, recorrido crítico RC3.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Estado inicial; correo nuevo camila.<ejecución>@correo.cl.

**Procedimiento:**

1. Completar registrarse.html con datos ficticios y RUT válido.
2. Leer el código en la bandeja de prueba.
3. Ingresarlo en verificar_correo.html.
4. Iniciar sesión con la cuenta nueva.

**Resultado esperado:**

- S09 201 y paso a verificar_correo.html.
- S10 200 con aviso de correo verificado.
- S07 200 y sesión de cliente.

**Verificación:** Capturas; solicitudes S09, S10 y S07 con cid; consulta a MongoDB de clients, users y outbox.

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P20. RUT inválido, código inválido y cuenta sin verificar se rechazan

**Identificación:** flujo F08, criterio CA08, escenario Rechazo, recorrido crítico RC3.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Estado inicial.

**Procedimiento:**

1. Registrar con RUT 12.345.678-9.
2. Registrar una cuenta válida y, sin verificar, intentar iniciar sesión.
3. Ingresar un código inválido en verificar_correo.html.

**Resultado esperado:**

- Mensaje "RUT inválido. Formato: 12.345.678-5." sin enviar S09.
- S07 403 "Debes verificar tu correo antes de iniciar sesión".
- S10 400 y mensaje "El código no es válido o ya se usó."

**Verificación:** Capturas; registro de red; consulta a MongoDB (email_verificado=false).

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P21. Un cambio en Mi cuenta persiste en una nueva sesión

**Identificación:** flujo F09, criterio CA09, escenario Éxito, recorrido crítico RC3.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de ana.

**Procedimiento:**

1. En mi_cuenta.html cambiar el teléfono a +56 9 1111 2222 y guardar.
2. Cerrar sesión, volver a entrar y abrir Mi cuenta.

**Resultado esperado:**

- Aviso "Tus datos quedaron guardados." y S12 200.
- En la nueva sesión el teléfono sigue cambiado.
- fn_clients.clients tiene el teléfono nuevo.

**Verificación:** Capturas; solicitudes S12 y S11 con cid; consulta a MongoDB.

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P22. Sin sesión o con la sesión revocada no se accede a Mi cuenta

**Identificación:** flujo F09, criterio CA09, escenario Rechazo, recorrido crítico RC3.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sin sesión; luego sesión de ana revocada en el servidor (se borran sus sesiones en fn_auth.sessions).

**Procedimiento:**

1. Abrir mi_cuenta.html sin sesión.
2. Iniciar sesión, revocar la sesión en el servidor y guardar un cambio.

**Resultado esperado:**

- Mensaje "Para ver esta página debes iniciar sesión." sin llamadas a S11.
- La acción con la sesión revocada recibe 401 y la página vuelve al login con "Tu sesión expiró. Inicia sesión de nuevo."

**Verificación:** Capturas; solicitud 401 con cid; log de auth con el token inactivo.

**Restauración:** No cambia datos.

### P23. El mensaje de contacto llega y queda guardado

**Identificación:** flujo F10, criterio CA10, escenario Éxito.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sin sesión.

**Procedimiento:**

1. Enviar contacto con correo inválido.
2. Enviar contacto con datos válidos.

**Resultado esperado:**

- Primero: aviso de completar con un correo válido, sin S17.
- Después: S17 201 y "¡Gracias …! Recibimos tu mensaje…"
- El mensaje queda en fn_clients.contact_messages.

**Verificación:** Capturas; registro de red; consulta a MongoDB.

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P24. El admin edita y da de baja a un cliente

**Identificación:** flujo F11, criterio CA11, escenario Éxito.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de admin; cliente pedro@correo.cl activo.

**Procedimiento:**

1. En administracion.html editar la comuna de pedro a Ñuñoa.
2. Darlo de baja (dos clics).
3. Intentar iniciar sesión como pedro.

**Resultado esperado:**

- S15 200 y aviso de datos guardados.
- S16 204 y la fila muestra Activo: No.
- El login de pedro responde 403.

**Verificación:** Capturas; solicitudes con cid; consultas a MongoDB de clients y users.

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P25. El admin crea un usuario y le cambia el perfil

**Identificación:** flujo F12, criterio CA12, escenario Éxito.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de admin.

**Procedimiento:**

1. Crear cajero2.<ejecución>@frionatural.cl con perfil cajero.
2. Cambiar su perfil a despacho.
3. Entrar con esa cuenta.

**Resultado esperado:**

- S30 201 y S31 200 con sus avisos.
- Al entrar, la cuenta llega a despacho.html y ve el enlace Despacho, no Cajero.

**Verificación:** Capturas; solicitudes con cid; consulta a MongoDB de users.

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P26. Un cliente no puede usar la administración

**Identificación:** flujo F12, criterio CA12, escenario Rechazo.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de ana.

**Procedimiento:**

1. Abrir administracion.html.
2. Llamar desde la consola GET /admin/users.

**Resultado esperado:**

- Mensaje "Tu cuenta no tiene permiso para ver esta página."
- La API responde 403.

**Verificación:** Captura; solicitud 403 con cid; log del gateway con la ruta denegada.

**Restauración:** No cambia datos.

### P27. El panel de despacho recibe pedidos en vivo y avanza su estado

**Identificación:** flujo F13, criterio CA13, escenario Éxito.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Sesión de despacho en despacho.html conectada en vivo.

**Procedimiento:**

1. Mientras el panel está abierto, ana paga un pedido nuevo.
2. Pasar ese pedido a EN_PREPARACION.

**Resultado esperado:**

- En menos de 5 s aparece el evento del pedido y la fila en la tabla.
- S22 200 y el pedido queda EN_PREPARACION en MongoDB.

**Verificación:** Capturas con hora; eventos recibidos; solicitudes con cid; logs del gateway (SSE) y orders (gRPC).

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P28. El panel en vivo se recupera tras reiniciar orders

**Identificación:** flujo F13, criterio CA13, escenario Recuperación.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Panel de despacho abierto en vivo.

**Procedimiento:**

1. Reiniciar el contenedor orders.
2. Pagar un pedido nuevo.

**Resultado esperado:**

- El indicador vuelve a "En vivo" después de la reconexión.
- El evento del pedido nuevo aparece sin recargar la página.

**Verificación:** Capturas del indicador y de los eventos; logs del gateway y orders.

**Restauración:** El contenedor orders queda iniciado.

### P29. El cajero emite la boleta sin duplicarla

**Identificación:** flujo F14, criterio CA14, escenario Éxito.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Pedido pagado; sesión de cajero.

**Procedimiento:**

1. En cajero.html emitir la boleta del pedido.
2. Emitirla otra vez.
3. Como ana, ver la boleta en Mis pedidos.

**Resultado esperado:**

- S23 201 con neto + IVA = total.
- La segunda emisión devuelve el mismo número.
- Ana ve la boleta con el mismo número.

**Verificación:** Capturas; solicitudes con cid; consulta a MongoDB de receipts (una sola boleta).

**Restauración:** Se restaura con docker compose down -v al final de la ejecución.

### P30. El dueño ve las ventas del período y el cajero no

**Identificación:** flujo F15, criterio CA15, escenario Éxito.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Al menos un pedido pagado en el período; sesión de dueño.

**Procedimiento:**

1. Abrir reporte.html con el mes en curso.
2. Como cajero, abrir reporte.html y llamar S25.

**Resultado esperado:**

- El total coincide con la suma de los pedidos pagados en MongoDB y se muestra la frescura.
- El cajero ve "Tu cuenta no tiene permiso para ver esta página." y S25 responde 403.

**Verificación:** Capturas; solicitudes con cid; comparación con MongoDB; logs de analytics.

**Restauración:** No cambia datos.

### P31. Protocolo manual de interfaz responsiva

**Identificación:** flujo Responsivo, criterio CA01 a CA09, escenario Manual.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Capturas de las ejecuciones en viewport móvil.

**Procedimiento:**

1. Revisar en las capturas móviles de los recorridos críticos que la cabecera, los formularios, las tablas y los mensajes se lean completos y sin desbordes horizontales.

**Resultado esperado:**

- Todos los elementos de acción visibles y usables; las tablas se desplazan dentro de su contenedor; los mensajes se leen completos.

**Verificación:** Lista de revisión en docs/validacion/03_protocolo_responsivo.md con las capturas revisadas.

**Restauración:** No cambia datos.

### P32. El gateway limita los intentos de inicio de sesión

**Identificación:** flujo F01, criterio CA01, escenario Límite.

**Precondiciones:** versión declarada en el registro de la ejecución; entorno Docker local; Se ejecuta al final, porque bloquea el inicio de sesión por un minuto.

**Procedimiento:**

1. Intentar iniciar sesión 25 veces seguidas con una clave incorrecta.

**Resultado esperado:**

- Después de 20 intentos el gateway responde 429 "Demasiadas solicitudes, intenta en un minuto" y la interfaz lo muestra.

**Verificación:** Captura del mensaje; conteo de respuestas 401 y 429.

**Restauración:** Esperar un minuto.
