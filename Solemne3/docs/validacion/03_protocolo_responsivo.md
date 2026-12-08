# Protocolo manual de interfaz responsiva (prueba P31)

Las acciones, validaciones y mensajes de los recorridos críticos en móvil se ejecutan de forma automática (en la
versión final, RUN17 y RUN18). Esta revisión manual complementa esas ejecuciones con lo que un script no juzga bien:
si cada pantalla se lee y se usa con comodidad en un teléfono.

## Condiciones

- Viewport móvil de 390 x 844 px con escala 3, emulado en Google Chrome con Playwright (no es un dispositivo físico).
- Cada pantalla se abre con el perfil que corresponde y con datos de prueba recién restaurados.
- `tests/e2e/responsivo.py` abre las 15 pantallas, mide si la página se desborda hacia el costado o si algún control
  queda fuera del ancho visible, y guarda una captura de página completa de cada una. Luego una persona revisa cada
  captura con la lista de abajo.

## Lista de revisión

1. La cabecera, la navegación y el pie se ajustan al ancho y no se superponen.
2. Los formularios muestran cada campo con su etiqueta y se pueden completar sin desplazarse hacia el costado.
3. Los botones de acción se ven y se pueden presionar sin desplazar la página ni la tabla hacia el costado.
4. Los datos de las tablas se leen completos, sin palabras cortadas ni columnas escondidas.
5. Los mensajes de éxito, error y advertencia se leen completos.

## Revisión 1 (versión v2.3): fallida

Evidencias en `evidencias/v2.3/P31/`. La medición automática no encontró desbordes de página en las 15 pantallas, pero la
revisión de las capturas no cumplió los puntos 3 y 4:

- `inventario.html` (P31-REV-E11): la tabla muestra ID, Producto, Categoría y Precio; Stock, Disponible y el botón
  Guardar quedan a la derecha, fuera de la vista, hasta desplazar la tabla.
- `mis_pedidos.html` (P31-REV-E9): la lista aparece desplazada y corta el encabezado Fecha; en el detalle se corta
  Cantidad y no se ve el Subtotal.

El resto de las pantallas cumplió los cinco puntos. Se registró la incidencia I-05 (`04_incidencias.md`).

## Revisión 2 (versión v2.4, con la corrección de I-05): aprobada con un límite

Evidencias en `evidencias/v2.4/P31-v2/`. Sin desbordes en las 15 pantallas. En inventario, Mis pedidos y administración,
cada fila de tabla se muestra como una tarjeta con sus datos etiquetados y sus acciones visibles. Límite: despacho y
cajero se capturaron sin pedidos pagados, así que sus tablas no se vieron con filas.

## Revisión 3 (versión v2.5): aprobada

Evidencias en `evidencias/v2.5/P31-v3/`. Se repitió la revisión con un pedido pagado. Las 15 pantallas cumplen los cinco
puntos; despacho (P31-v3-REV-E13) y cajero (P31-v3-REV-E14) muestran el pedido como tarjeta con sus botones visibles.

## Revisión 4 (versión final v2.6, con I-07 e I-08 corregidas): aprobada

Evidencias en `evidencias/v2.6/P31-v4/`. Se repitió la revisión de la Revisión 3 sobre la versión final: las 15 pantallas
cumplen los cinco puntos y no hay desbordes. Esta es la revisión que se consolida en los resultados.
