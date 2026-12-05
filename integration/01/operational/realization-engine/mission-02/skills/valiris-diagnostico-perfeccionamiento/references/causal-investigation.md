# Investigaciones discriminantes

## Contenido

1. Cronología de respuesta y verdad de la operación.
2. Identidad, foco y pérdida de trabajo.
3. Composición inestable y contexto de render.
4. Operaciones sobre resultados y propuestas compartidas.
5. Evidencia útil y límites del instrumento.

## 1. Cronología de respuesta y verdad de la operación

Ante «responde tarde», identificar al menos el instante de entrada, la primera señal veraz, el inicio/fin del trabajo relevante y la confirmación autoritativa. Los intervalos explican problemas diferentes. Si la entrada se reconoce al instante pero la confirmación tarda, acortar una animación no acelera el servicio. Si una tarea síncrona bloquea presentación, un indicador insertado antes de esa tarea puede no llegar a pintarse.

En JavaScript, marcar entrada y trabajo con `performance.mark` es útil para instrumentación local. Un `requestAnimationFrame` anuncia una oportunidad de actualización; no prueba por sí solo que el píxel haya sido visto. Usar una traza de navegador o una grabación temporal cuando la conclusión dependa de la presentación. No convertir un cronómetro de test en INP de campo ni atribuir al producto toda carga de una máquina compartida.

**Experimento discriminante.** Mantener UI y consultas; controlar únicamente el orden de entrega de respuestas. Emitir A y luego B, entregar B primero y A después. Si A reemplaza B, existe una causalidad de lectura obsoleta. Vincular respuesta al identificador de consulta vigente. Una prueba posterior invierte el orden y comprueba ausencia de regresión. En una escritura remota, ese guard local no corrige un servidor que haya aplicado A después de B: examinar revisión, precondición o serialización real. Un simulador de red sólo demuestra esa política simulada.

**Intervención de oficio.** Reconocer la entrada inmediatamente sin afirmar éxito: selección provisional, estado de guardado y trabajo recuperable. En error, conservar borrador y explicar si el efecto es fallido o desconocido. Evitar el mensaje «no se guardó» cuando la conexión se perdió después de enviar y no existe confirmación. El conocimiento causal evita que una solución visual convierta incertidumbre en falsedad.

## 2. Identidad, foco y pérdida de trabajo

Fijar un episodio reproducible: abrir entidad X, editar sin confirmar, filtrar/reordenar, volver. Observar qué permanece: ID, nodo, selección, cursor, borrador, URL, scroll y entidad autoritativa. No declarar continuidad porque la tarjeta conserva el mismo aspecto.

**Hipótesis rivales.** Un campo puede perder texto por remontaje, por sincronización indebida de props, por una respuesta obsoleta o porque se guardó en un soporte que no sobrevive al cambio. Cambiar una clave arregla alguna de esas causas y crea otras. Inspeccionar si se destruye el nodo, qué evento dispara el reset y quién tiene autoridad sobre el valor.

**Caso de foco.** Si un resultado sigue existiendo tras ordenar, mantener su identidad para conservar foco. Si desaparece por una acción explícita, seleccionar una continuación comprensible y anunciar el efecto cuando sea necesario. No devolver siempre a inicio ni enfocar la nueva primera fila a ciegas. El contrato de foco depende de la operación: cerrar diálogo suele devolver al disparador; eliminar ese disparador obliga a otra continuación lógica.

**Persistencia.** Probar recarga y una sesión nueva según la promesa. `localStorage` puede no estar disponible, contener JSON inválido o una versión incompatible. Un almacenamiento local no proporciona autenticación, confidencialidad respecto a otros scripts del mismo origen ni sincronización entre dispositivos. Conservar exportación o copia cuando esa continuidad sea parte del alcance, y probar el error sin borrar trabajo ajeno. Las pruebas deben usar claves y perfiles aislados.

**Restauración.** Una copia completa puede reintroducir una referencia retirada o dato obsoleto. Restaurar escritura propia y metadatos permitidos no implica restaurar permiso. Distinguir la historia del ensayo del estado actual de sus fuentes. Es una causa semántica de fallo incluso cuando todos los bytes se restauran exactamente.

## 3. Composición inestable y contexto de render

Antes de retocar medidas, averiguar qué material está realmente renderizado: fuente y peso disponibles, imagen cargada, ancho del contenedor, zoom, escala, dirección y estilo calculado. El nombre CSS de una fuente no prueba que se use. Una imagen diferida puede producir un vacío que se confunda con una decisión compositiva.

**Perturbación focal.** Conservar contenido y viewport; esperar carga de fuente y capturar de nuevo. Si cambia wrapping, intervenir sobre métricas, estrategia de carga, reserva de espacio o recomposición. Si las métricas permanecen y la masa visual parece desplazada, estudiar alineación óptica. No aplicar compensaciones ópticas a marcas cuantitativas cuyo lugar codifica valor.

**Acentos en competencia.** Reducir temporalmente uno de los canales de saliencia —tamaño, luminancia, saturación, movimiento o aislamiento— permite ver si cambió el agrupamiento. Esta prueba ayuda a decidir dónde redistribuir intensidad; no prescribe retirar riqueza. Si la dirección depende de polifonía, la solución puede ser articular dos focos en relación y dejar una pausa entre ellos.

**Contenido estrecho.** Revisar ancho mínimo intrínseco, `min-width: auto`, cadenas largas, celdas y elementos absolutamente posicionados antes de introducir cortes arbitrarios. A veces `min-width: 0` permite encoger un hijo flex/grid; en otros casos ocultaría información que debe conservar ancho o permitir scroll. Comprobar la operación que la disposición debe sostener, no sólo que desaparezca el desbordamiento.

**Fondo compuesto.** Una pareja de tokens puede tener contraste suficiente y fallar con alpha, imagen, blend o estado hover. Inspeccionar la capa efectiva bajo el texto en la región afectada. Si una textura aporta carácter, estudiar apoyo opaco local, sombreado controlado, recorte o desplazamiento del bloque antes de eliminar el material. La accesibilidad efectiva y la dirección se integran en esa decisión.

## 4. Operaciones sobre resultados y propuestas compartidas

Si manipular un resultado cambia varias causas, la inestabilidad puede proceder del modelo inverso y no del gesto. Para un total `T = 3w + 2g`, variar T admite distintas parejas `(w,g)`. Fijar g permite calcular w; fijar w permite calcular g. Una política de menor cambio sería otra decisión con sus unidades y límites. Hacer visible cuál se aplica y no inferir intención única de la posición final del puntero.

Comprobar restricciones activas, dominio válido, saturación y reversibilidad. Si no hay solución, mantener un estado explicable sin fabricar un valor que contradiga el anclaje. Si la trayectoria debe conservarse, una alternativa que sólo permite un valor final puede ser insuficiente. Recuperar RE-O06/C09 y la ingeniería pertinente.

Si una propuesta compartida aparece aprobada después de editarse, observar referente, versión y alcance de cada respuesta. Mantener el acuerdo histórico y retirar su vigencia sobre lo cambiado cuando corresponda al contrato. La sincronización de documentos no genera acuerdo y un permiso técnico no crea autoridad institucional. No inventar reglas de consenso; investigar las que la aplicación debe materializar.

## 5. Evidencia útil y límites del instrumento

Mantener preguntas acotadas y conservar originales. Un archivo JSON útil incluye caso, revisión de fuentes, condiciones, acciones, resultado y evidencia. El formato puede ser más simple para un ajuste pequeño. Si el registro deriva datos de otro archivo, conservar el original y el proceso; una tabla resumida no sustituye la traza.

Comprobar el denominador del detector: archivos y estados leídos, exclusiones, errores, filtros y función realmente ejecutada. Una expresión regular no reconstruye cascada ni DOM; un test de presencia no acredita conducta; un snapshot aceptado puede consolidar el defecto. No convertir un umbral de diferencia de píxeles en juicio de belleza.

Cuando el test falla, distinguir fallo del producto, fallo del instrumento y condición que no fue alcanzada. Reparar el instrumento si corresponde y volver al fenómeno; no renombrar el resultado como aprobado. Una revisión independiente necesita poder recorrer la evidencia sin depender del relato del autor.

Procedencia intelectual: RE-E01/E02/E05, RE-O01–O04, RE-C03/C09, RE-A01/A02 y capítulo aplicado 06; ver [índice canónico](../../../shared/heritage-index.md). Los casos de esta referencia son ejemplos de razonamiento, no ejecuciones acreditadas.
