# Cómo iniciar y probar Frío Natural

Todo corre en contenedores de Docker, en el mismo computador (`127.0.0.1`) y con datos ficticios. Los comandos se
ejecutan desde la carpeta `Solemne3`.

## Requisitos

Docker Desktop instalado y abierto. No hay que configurar nada más. La primera vez se descargan las imágenes base y
se construyen las del backend, lo que toma unos minutos; después el arranque tarda segundos.

Para las pruebas automáticas y los scripts de apoyo también hace falta Python 3.12 o superior, con las dependencias
instaladas una vez:

```powershell
py -m pip install -r requirements.txt
py -m pip install playwright==1.58.0
```

Las pruebas desde el frontend usan Google Chrome instalado en el equipo (Playwright lo controla con `channel="chrome"`;
no hay que descargar otro navegador).

## Levantar, revisar y detener

```powershell
docker compose up -d --build
docker compose ps
```

Deben aparecer 11 contenedores en `Up`. `preparar` no sale en la lista: es el paso que crea los secretos en Vault, el
certificado TLS de gRPC y los datos de prueba, y termina antes de que arranquen los servicios (con
`docker compose ps -a` aparece como `Exited (0)`).

- Frontend: `http://127.0.0.1:5500/index.html`
- API Gateway: `http://127.0.0.1:8000/api/v1`

Para apagar todo y volver al estado inicial (borra los datos de prueba):

```powershell
docker compose down -v
```

## Contenedores

| Contenedor | Qué es | Puerto en el equipo |
|---|---|---|
| `frontend` | Las páginas del sitio (nginx) | 5500 |
| `gateway` | API Gateway, la única entrada que usa el navegador | 8000 |
| `vault` | Administrador de secretos (modo desarrollo, en memoria) | 8200 |
| `auth` | Auth Service: login, sesiones y perfiles | 8100 |
| `inventory`, `orders`, `clients`, `payments`, `analytics` | Servicios del backend | 8001 a 8006, y 50051 (gRPC de orders) |
| `graphql` | GraphQL Gateway privado | 8005 |
| `mongo` | MongoDB, una base por servicio | 27018 |

En Docker Desktop aparecen agrupados bajo `frio-natural`. Se construyen solo dos imágenes propias:
`frio-natural-backend`, que comparten los servicios Python y `preparar`, y `frio-natural-graphql`. Todos los puertos
se publican solo en `127.0.0.1` y los servicios privados rechazan cualquier llamada que no traiga su secreto. Para ver
los datos con MongoDB Compass, conéctense a `mongodb://localhost:27018`. Se usa ese puerto y no el 27017 para no chocar
con un MongoDB que ya esté instalado en el equipo.

Los logs de cada contenedor se ven en Docker Desktop o con `docker compose logs -f gateway auth inventory`. La carpeta
`.runtime` guarda el token de Vault, el certificado y los secretos de la ejecución actual: está ignorada por git y no
se entrega.

## Cuentas de prueba

Todas usan la clave `Demo1234`.

| Correo | Perfil | Páginas propias |
|---|---|---|
| `admin@frionatural.cl` | admin | Inventario, Administración, Despacho, Cajero y Reporte |
| `dueno@frionatural.cl` | dueño | Inventario (solo stock y disponibilidad) y Reporte |
| `cajero@frionatural.cl` | cajero | Cajero (boletas) |
| `despacho@frionatural.cl` | despacho | Despacho en vivo |
| `ana@correo.cl` | cliente | Mis pedidos y Mi cuenta; puede comprar |
| `pedro@correo.cl` | cliente | Igual que ana (sirve para probar el acceso a pedidos ajenos) |

## Recorrido de una compra

1. Abrir `pedidos_online.html`, agregar productos al carrito e ir al carrito.
2. Completar el envío y presionar **Pasar al pago**. Si no hay sesión, pide iniciarla y vuelve al carrito.
3. En el pago, elegir un medio y confirmar. La pantalla queda esperando al proveedor y muestra el comando para
   confirmarlo, con la referencia `SBX-…` y el monto.
4. El proveedor de pagos es un doble de prueba. Para confirmar el pago, correr ese comando en otra terminal:

   ```powershell
   py scripts\simular_pago.py <referencia SBX-...> <monto sin puntos>
   ```

   La pantalla pasa sola a "Pago aprobado". Con `RECHAZADO` como tercer argumento se prueba el rechazo.
5. En **Mis pedidos** se ve el pedido con su detalle (consultado por GraphQL), se puede anular o ver la boleta.

## Registro de un cliente

1. Completar `registrarse.html`. La página pasa a `verificar_correo.html`.
2. El correo es un doble de prueba. Para leer el código:

   ```powershell
   py scripts\ver_correo.py <correo registrado>
   ```

3. Pegar el código en la página de verificación e iniciar sesión.

## Pruebas automáticas

**Pruebas del backend** (42 pruebas de API, con los contenedores levantados y datos recién restaurados):

```powershell
py -m pytest tests -q --ignore=tests/e2e
```

**Pruebas desde el frontend** (los recorridos del protocolo, en Chrome). El script restaura el estado inicial, ejecuta
las pruebas y deja el registro y las evidencias en `evidencias/<versión>/<ejecución>/`:

```powershell
py tests\e2e\recorridos.py RUN99                              # todas las pruebas, escritorio
py tests\e2e\recorridos.py RUN98 --solo-criticas --viewport movil
```

El protocolo de las pruebas está en `docs/validacion/02_protocolo.md`. La última prueba de la suite del backend y la
prueba P32 agotan a propósito el límite de inicios de sesión: después hay que esperar un minuto antes de entrar desde
el navegador.

## Problemas frecuentes

| Síntoma | Qué hacer |
|---|---|
| `docker` no responde | Abrir Docker Desktop y esperar a que el motor esté corriendo |
| `no configuration file provided: not found` | Ejecutar los comandos desde la carpeta `Solemne3` |
| `port is already allocated` al levantar | Otro programa usa uno de los puertos de la tabla de contenedores. Cerrarlo y volver a levantar |
| El pago sigue en "Esperando la confirmación del proveedor de pagos" | Falta confirmarlo: correr el comando que muestra la página (paso 4 del recorrido de compra) |
| `simular_pago.py` responde 401 o 409 | La referencia o el monto no coinciden, o el pago ya se confirmó. Copiar la referencia `SBX-…` exacta y el total sin puntos |
| `simular_pago.py` no puede leer el token de Vault | El sistema se levantó desde otra carpeta. El token queda en `.runtime` de la carpeta desde donde se levantó: levantarlo desde esta |
| "Demasiadas solicitudes, intenta en un minuto" al iniciar sesión | Se pasó el límite de 20 intentos por minuto (también ocurre después de las pruebas automáticas). Esperar un minuto |
| MongoDB Compass no muestra los datos | Conectarse a `mongodb://localhost:27018` |
| La página se ve como una versión anterior | Recargar sin caché con Ctrl+Shift+R |
