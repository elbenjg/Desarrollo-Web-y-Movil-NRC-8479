# Etapa 1. Línea base y alcance

Registrada el 26-11-2026, antes de completar la integración, sobre la versión v1.3, la del Avance 1.

## Caso e integrantes

- **Caso:** Heladería Frío Natural (caso 3, mismo modelo de negocio que el Caso 19): venta en local y venta web con
  despacho.
- **Integrantes:** Jaime y Benjamín.
- **Versión inicial:** frontend de la Solemne 1 (`frontend/`) y backend de la Solemne 2 (`backend/`), unidos en
  `Solemne3/` en la versión v1.0, más los incrementos INC01 a INC04 de `BITACORA.md` (versiones v1.1 a v1.3).

## Ficha del entorno y de las versiones

| Elemento | Versión o valor |
|---|---|
| Sistema operativo | Windows 11 Home 10.0.26200 |
| Docker Desktop / Compose | 29.9.2 / 5.6.1 (motor en WSL 2) |
| Imágenes base | `python:3.14-slim`, `node:24-alpine`, `hashicorp/vault:2.1.1`, `mongo:8.0`, `nginx:1.29-alpine` |
| Dependencias Python | Versiones fijas en `requirements.txt` (FastAPI 0.141.1, Uvicorn 0.53.0, Motor 3.7.1, grpcio 1.84.0, …) |
| Dependencias Node (GraphQL) | `package-lock.json` (Apollo Server Express 3.13.0, Express 4.21.2, GraphQL 15.10.3) |
| Python del equipo (pruebas) | 3.14.3 |
| Navegador de prueba | Google Chrome 158.0.8127.88 |
| Configuración | `docker-compose.yml`; sin secretos en el código: `preparar` genera secretos aleatorios en Vault en cada arranque |
| Datos | Ficticios, creados por `backend/seed.py` (7 productos, una cuenta por rol del personal y dos clientes) |
| Cuentas por rol | Una por perfil del personal y dos clientes, todas con la clave `Demo1234` (tabla en `docs/INICIO.md`) |
| Inicio | `docker compose up -d --build` (ver `docs/INICIO.md`) |
| Restauración del estado inicial | `docker compose down -v` y volver a levantar: borra los datos y se cargan de nuevo los ficticios |

## Componentes y dependencias

| Componente | Tipo | Comentario |
|---|---|---|
| Frontend (nginx), API Gateway, Auth Service, GraphQL Gateway, inventory, orders, clients, payments | Real | Código propio, cada uno en su contenedor |
| Vault | Real, en modo desarrollo | Datos en memoria; se reinicia en cada arranque |
| MongoDB | Real | Una base por servicio |
| analytics y gRPC (`Seguimiento`) | Real | Se mantienen las decisiones de la Unidad 2 (ADR-01 y ADR-02): el reporte de ventas se calcula aparte, alimentado por los eventos de pedidos vía gRPC, y el panel de despacho recibe esos eventos en vivo (gRPC convertido a SSE en el gateway) |
| Proveedor de pagos | **Doble de prueba** (sandbox simulado) | `payments` entrega una referencia y una URL ficticia; el aviso de pago firmado (HMAC) lo envía `scripts/simular_pago.py` o el script de pruebas. No acredita interoperabilidad con un proveedor real |
| Servicio de correo | **Doble de prueba** | `clients` guarda cada correo en la colección `fn_clients.outbox`; el código de verificación se lee desde ahí. No acredita entrega real de correos |

## Inventario de flujos

Criticidad: **Alta** si un fallo afecta dinero, stock, datos personales o el acceso; **Media** si afecta la operación
interna; **Baja** si es informativo. Estado inicial: el de esta línea base.

| ID | Requisito | Objetivo del usuario | Rol | Pantalla | Servicios y protocolos | Datos afectados | Criticidad y justificación | Estado inicial | Responsable | Dependencia externa | Criterio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F01 | RF12 | Entrar y salir de su cuenta | Todos | `iniciar_sesion.html` | S07, S08: REST → gateway → auth; Vault | Sesiones | Alta: da acceso a todo lo demás | Integrado (INC01) | Jaime | — | CA01 |
| F02 | RF7, RF10 | Mantener productos, stock y disponibilidad | admin, dueño | `inventario.html` | S01, S03-S06: REST → gateway → inventory | Productos, stock | Alta: el stock y el precio determinan qué se vende | Integrado (INC02) | Benjamín | — | CA02 |
| F03 | RF1, RF7 | Ver la carta con productos disponibles | Visitante | `pedidos_online.html` | S01: REST → gateway → inventory | Lectura | Media: una carta desactualizada vende productos sin stock | Usa datos locales de `productos.js` | Jaime | — | CA03 |
| F04 | RF1 | Comprar lo que tiene en el carrito | Cliente | `carrito.html` | S18: REST → gateway → orders → inventory (reserva) | Pedidos, stock | Alta: crea pedidos y descuenta stock | El carrito vive solo en el navegador; no crea pedidos | Jaime | — | CA04 |
| F05 | RF2, RF14 | Pagar el pedido | Cliente | `pago.html` | S26, S27: REST → gateway → payments → orders; S28 aviso del proveedor | Pagos, estado del pedido | Alta: dinero y paso a preparación | No llama al backend | Jaime | Proveedor de pagos (doble de prueba) | CA05 |
| F06 | RF1, RF3 | Ver sus pedidos con detalle de productos y pagos | Cliente | `mis_pedidos.html` | S32 (G01, G02): GraphQL → orders, inventory, payments | Lectura | Alta: datos personales; no debe ver pedidos ajenos | No existe la pantalla | Jaime | — | CA06 |
| F07 | RF3 | Anular un pedido con motivo | Cliente, admin | `mis_pedidos.html` | S21: REST → gateway → orders → inventory (libera stock) | Estado del pedido, stock | Alta: devuelve stock y cambia el estado | No existe la pantalla | Jaime | — | CA07 |
| F08 | RF5, RF6, RF11 | Crear su cuenta y verificar el correo | Visitante, admin | `registrarse.html`, `verificar_correo.html` | S09, S10: REST → gateway → clients → auth | Clientes, usuarios | Alta: datos personales y creación de credenciales | Solo valida el formulario; no existe la verificación | Benjamín | Correo (doble de prueba) | CA08 |
| F09 | RF5 | Ver y corregir sus datos | Cliente | `mi_cuenta.html` | S11, S12: REST → gateway → clients | Clientes | Media: datos personales propios | No existe la pantalla | Benjamín | — | CA09 |
| F10 | RF15 | Enviar un mensaje de contacto | Visitante | `contacto.html` | S17: REST → gateway → clients | Mensajes | Baja: informativo | Solo muestra un mensaje local | Benjamín | — | CA10 |
| F11 | RF6, RF10 | Administrar clientes | admin | `administracion.html` | S13-S16: REST → gateway → clients | Clientes | Media: datos personales de terceros | No existe la pantalla | Benjamín | — | CA11 |
| F12 | RF10, RF12 | Crear usuarios y asignar perfiles | admin | `administracion.html` | S29-S31: REST → gateway → auth | Usuarios, roles | Alta: una falla permitiría escalar privilegios | No existe la pantalla | Benjamín | — | CA12 |
| F13 | RF13, RF2 | Atender los pedidos pagados en orden de llegada | despacho, admin | `despacho.html` | S19, S22: REST; S33: SSE ← gateway ← gRPC orders | Estado del pedido | Media: operación interna | No existe la pantalla | Jaime | — | CA13 |
| F14 | RF4, RF8 | Emitir la boleta de una venta | cajero, admin | `cajero.html` | S19, S23, S24: REST → gateway → orders → clients (envío) | Boletas | Media: documento de la venta | No existe la pantalla | Benjamín | Correo (doble de prueba) | CA14 |
| F15 | RF9 | Revisar las ventas por período | dueño, admin | `reporte.html` | S25: REST → gateway → analytics (alimentado por gRPC desde orders) | Lectura | Media: decisiones del negocio | No existe la pantalla | Jaime | — | CA15 |
| F16 | — | Navegar y ver información del local | Visitante | `index.html`, `locales.html`, `sobre_nosotros.html`, `carta.html` | Sin servicio | — | Baja: contenido estático | Estático | Benjamín | — | Fuera del alcance de servicios |

## Recorridos críticos seleccionados

| ID | Recorrido | Flujos | Qué cubre | Servicios |
|---|---|---|---|---|
| RC1 | Compra completa del cliente | F03 → F04 → F05 → F06 | Lectura (carta y Mis pedidos), cambio persistente (pedido, stock, pago) y acceso protegido (pedido propio y ajeno) | inventory, orders, payments, GraphQL |
| RC2 | Mantención del inventario | F02 | Cambio persistente (stock), acceso protegido por rol y caída de una dependencia | inventory |
| RC3 | Registro y perfil del cliente | F08 → F01 → F09 | Cambio persistente (cuenta y perfil), rechazo de datos inválidos y acceso protegido (perfil con sesión) | clients, auth |

La selección no saca del alcance a los demás flujos: F07 y F10 a F15 tienen sus propias pruebas en el protocolo.

## Diagrama del recorrido de las solicitudes

`docs/diagramas/recorrido.dsl` (Structurizr DSL), con las dos vistas principales exportadas a
PNG en el mismo directorio.

## Limitaciones iniciales

1. Todo corre en un solo equipo (`127.0.0.1`); no hay red ni carga reales.
2. Vault corre en modo desarrollo: datos en memoria y token raíz visible en su propio log.
3. Entre el navegador y el gateway se usa HTTP; TLS solo existe en el canal gRPC.
4. El proveedor de pagos y el correo son dobles de prueba.
5. Los datos son ficticios y pocos (7 productos, una cuenta por rol del personal y dos clientes).
6. Las pruebas móviles usan emulación de viewport en Chrome, no dispositivos físicos.
7. Quien ejecuta las pruebas es el mismo equipo que implementó los flujos.
