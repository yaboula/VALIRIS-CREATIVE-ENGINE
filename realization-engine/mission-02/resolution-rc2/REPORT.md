# Informe al propietario · Realization Engine 0.1.0-rc.2

**Fecha:** 5 de diciembre de 2026. **Responsabilidad:** constructor de la candidata. **Base exacta:** `0d09e2304643aa68a915efd847db874b6105bddd`. **Destino propuesto:** `yaboula/VALIRIS-CREATIVE-ENGINE`, rama independiente `realization/rc2-audit-resolution`. **Publicación:** pendiente de confirmación expresa tras rechazo automático; entrega local completa.

## Resultado y alcance del cierre

RC2 resuelve los cinco hallazgos encargados: MAT-01, MAT-02, TI-01, TI-02 e IH-02. Las correcciones de comportamiento se comprobaron en las fuentes finales mediante reproducciones de los episodios independientes, contracasos de concurrencia y fallo, regresiones próximas y observación de la aplicación renderizada. El resultado del constructor es **candidata preparada para la comprobación independiente de cierre**. El dictamen independiente original permanece intacto; este informe no anticipa una aprobación del auditor.

La intervención conserva la constitución intelectual, las cinco especializaciones, sus doce referencias próximas, las formulaciones de las 42 unidades históricas, las decisiones anteriores, Misión 1 y Creative Engine. La aplicación PULSO conserva sus cinco archivos de producto. Los cambios de Claros se concentran en persistencia y recuperación y en la composición de su cabecera. La investigación y la colección no se reconstruyen.

El [registro individual](resolutions.json) relaciona cada hallazgo con su causa, cambios y evidencia. [verification.json](verification.json) fija las corridas finales, su unidad de recuento y su correspondencia con los hashes de las fuentes. [preservation.json](preservation.json) inventaría todos los archivos de RC1, las modificaciones autorizadas y las adiciones. Los recibos de entrega identifican por separado el commit fuente y los ZIP derivados: un archivo no pretende contener el hash de sí mismo.

## MAT-01 · Conservación efectiva de la escritura

### Causa y reproducción

RC1 escribía en una única clave de localStorage el estado completo que cada pestaña mantenía en memoria. Una pestaña abierta antes de una edición conservaba un texto anterior. Seguir una huella o incorporar una referencia desde ella volvía a guardar ese snapshot, aunque esa operación no pretendía editar la escritura. La pestaña autora seguía mostrando su texto y una confirmación que ya no correspondía a lo almacenado.

Se reprodujeron los dos episodios exactos del auditor en RC1: el texto `Texto propio guardado desde pestaña A.` seguido de T-04 desde B, y `SEGUNDO ENSAYO: texto guardado A.` seguido de la incorporación de las jardineras desde B. Se conservaron los textos, viewport 1280 × 800, acciones ordinarias y esperas de 250/100 ms. Ambos perdían lo guardado al recargar. Las tres fuentes RC1 usadas coinciden byte a byte con la candidata auditada. Los originales M3 y las nuevas reproducciones tienen procedencia separada.

### Mecanismo corregido

La autoridad local pasa a IndexedDB. Una transacción `readwrite` lee la revisión vigente y guarda conjuntamente documento, revisión de escritura y recibo de operación. La confirmación llega al completarse la transacción, no al tener éxito una petición individual. Las operaciones también tienen alcance: un filtro modifica el filtro; una incorporación modifica referencias. Ninguna vuelve a escribir notas o intención desde una copia global obsoleta.

El ensayo, cada instancia de página y cada operación tienen identidad propia. El esquema del formato y la revisión del contenido son conceptos distintos. Notas e intención tienen tokens independientes: las ediciones de campos diferentes se conservan juntas. Cuando dos escrituras del mismo campo parten de una base superada, se conserva una rama de conflicto en lugar de reemplazar silenciosamente la versión previa. La interfaz permite leer las versiones, recuperar una y descargar el historial de escritura propia. También se conserva una edición cuyo valor es vacío.

Resolver una discrepancia vuelve a comprobar la base dentro de la transacción y afecta solamente a las ramas que la persona había visto. Una tercera edición llegada después sigue disponible. El historial conserva la versión desplazada; restaurar no equivale a borrar el resto. La lista se amplía progresivamente sin poda silenciosa para cumplir un máximo arbitrario.

Para el intervalo anterior a la confirmación, cada input intenta guardar una copia local con clave exclusiva por UUID. Este journal no se utiliza como exclusión mutua ni como una supuesta transacción de localStorage. Se retira sólo después del commit. Un recibo persistido en la misma transacción hace idempotente la repetición si una página se cierra entre el commit y la limpieza. Las notificaciones entre pestañas ayudan a actualizar la presentación, pero la seguridad no depende de recibirlas: se verifica de nuevo dentro de la autoridad transaccional.

### Recuperación y lenguaje de la interfaz

La interfaz distingue guardando, guardado en este navegador, versiones conservadas y guardado sin confirmar. Si otra pestaña guardó algo distinto de lo que continúa visible, se explica esa diferencia. Una actualización ajena no sustituye el texto activo ni la selección; una respuesta tardía tampoco pisa un input posterior pendiente.

Un fallo de IndexedDB mantiene el texto visible y, cuando pudo escribirse, su copia pendiente. Si falla el journal pero IndexedDB confirma, el guardado sigue siendo válido. Si fallan ambos, no se promete recuperar tras recarga: se conserva la escritura en la página y se ofrece descargarla. Reintentar, descargar escritura visible, descargar copias pendientes y acceder a las versiones son recorridos comprobados. Los avisos de legado ilegible y de operaciones pendientes tienen espacios separados para que uno no suprima la recuperación del otro.

La migración de esquemas 1/2 crea una única identidad incluso cuando se abren dos pestañas a la vez. La clave anterior permanece intacta. Un formato desconocido conserva sus bytes y descarga; las nuevas escrituras usan un documento separado. Una copia de journal ilegible o ajena no bloquea la recuperación de otras copias válidas. Las páginas RC1 que sigan abiertas no pueden sobrescribir la nueva base; no se afirma sincronización retroactiva continua con esas páginas antiguas.

### Referencias y límites

Se preservan la consulta histórica, comparación, incorporación explícita, retirada y deshacer. El historial de escritura y los recibos no conservan extractos de fuentes. Deshacer compara el token de la referencia para no invertir una modificación posterior de otra pestaña. La retirada incrementa una época que impide que un undo antiguo restaure una cita, incluso después de una reapertura. Recuperar un extracto requiere una nueva consulta explícita.

Esta persistencia pertenece al navegador y al origen, incluido el puerto. Borrar los datos del sitio o perder el perfil puede eliminarla. Se solicita durabilidad estricta al navegador; no se convierte esa solicitud en garantía frente a daño físico. No hay servidor, cuenta ni copia entre dispositivos. El historial puede alcanzar cuota: se trata el fallo y se mantiene la exportación, sin destruir versiones para ocultarlo. El [informe técnico de MAT-01](persistence/RESOLUTION.md) desarrolla estas decisiones y sus fuentes.

### Conocimiento disponible y utilización

El recurso `state-and-recovery.md` ya distinguía identidad, revisión, recuperación, los límites de localStorage, la ausencia de compare-and-swap y una autoridad transaccional local en IndexedDB. La continuidad de operaciones también exigía deshacer con alcance. RC1 había probado parseo, cuota y recarga dentro de una página, pero no había convertido ese conocimiento en un modelo seguro entre dos páginas vivas.

El diagnóstico es una **deficiencia de utilización y cobertura**, no una carencia del conocimiento constitutivo. Se corrigen modelo, integración y escenarios; no se añaden instrucciones redundantes a las especializaciones. El [análisis intelectual](knowledge/MAT-01-knowledge-use.md) relaciona los pasajes originales con el código y la batería anterior y los coteja con el subinforme intelectual de M3.

## MAT-02 · Cabecera que se recompone

La reproducción usa 320 × 720 y el espaciado exacto del auditor: interlineado 1,5, letras 0,12 em, palabras 0,16 em y margen inferior de párrafo 2 em. RC1 vuelve a producir un documento de 340 px. La perturbación temporal de wrap lo reduce a 320; retirarla devuelve 340. Esto relaciona el defecto con la composición de la cabecera, sin atribuirlo a una captura aislada.

RC2 añade doce líneas de CSS: tres pistas en ancho y una composición de dos filas en estrecho. Marca, nota, acceso «Mi ensayo» y contador permanecen visibles. La nota original también se muestra en estrecho. Se conserva texto, tamaño, foco y navegación; no se oculta ni recorta contenido para satisfacer una medición.

La ejecución final comprende 14 condiciones de cabecera y 53 aserciones. Comprueba el espaciado original, contenido largo, contador real, escritorio y ambos lados del punto de transformación, además del recorrido de teclado y el acceso al ensayo. Un contracaso vecino crea un conflicto real con dos textos largos, incluidas cadenas sin espacios: ambas versiones y sus acciones siguen completas y accesibles a 320 px. Se inspeccionaron ocho capturas finales. [Registro y revisión visual](header/RESOLUTION.md).

## TI-01 y TI-02 · Reproducción portable y cierre de recursos

Los siete runners activos de PULSO, el helper común y el ejemplo activo de movimiento comparten resolución de navegador: `BROWSER_EXECUTABLE`, después el alias compatible `VALIRIS_BROWSER_PATH` y, si ninguno existe, la instalación gestionada por Playwright. Una ruta explícita inválida produce fallo, sin adoptar otro ejecutable de forma silenciosa. Los recibos registran selector, ruta y versión. `/tmp/chromium` fue el ejecutable preparado en este laboratorio; dejó de ser un requisito fijo de los runners.

La adquisición del servidor y el navegador ocurre dentro de un ciclo con limpieza garantizada por `finally`. Se intenta cerrar ambos recursos de forma independiente, incluso si falla el cierre del navegador. Si `launch` falla, se escribe una salida estructurada que identifica la etapa, el alcance anterior a cualquier escenario, el ejecutable solicitado y el resultado de limpieza. No se cuenta una prueba de aplicación que nunca empezó.

La matriz de instrumentos completa 23 escenarios: siete recorridos normales con una ruta alternativa que contiene espacios, siete rechazos con ruta principal inválida, alias, precedencia, caché gestionada controlada, ejemplo de movimiento y fallos de preparación/cierre. El recorrido principal conserva y vuelve a ejecutar sus doce grupos de PULSO. Las rutas alternativas y la caché controlada apuntan al mismo binario; no prueban otro motor ni una descarga diferente.

Además se ejecuta intacto el script original del auditor contra el runner RC1 exacto: ignora la configuración y necesita watchdog tras el rechazo. Los mismos bytes de inyección aplicados a los archivos RC2 respetan la configuración, producen el recibo, salen con código 1 y dejan el puerto cerrado. Las diez comprobaciones del cotejo pasan. El rechazo es sintético; no se presenta como un crash real observado. [Documentación de reproducción y límites](instruments/README.md).

## IH-02 · Rutas de recuperación pertinentes

RE-O07 conduce directamente a **Oportunidades, memoria y recomposición** en `operations-and-continuity.md`. RE-M06 facilita microcopy aplicado de Misión 1, escritura operativa y las relaciones de composición y tipografía. El generador se corrige junto con el índice y el registro generado, evitando que regenerar vuelva a introducir el defecto.

Las formulaciones originales, sus límites y las otras cuarenta correspondencias permanecen iguales. La pertinencia se establece leyendo el desarrollo de cada destino; la resolución de un enlace sólo verifica acceso. Las 166 comprobaciones del instrumento acreditan identidades, conservación, rutas, anclas y trazabilidad de la lectura semántica. No son 166 experimentos de producto. [Lectura semántica y evidencia](knowledge/IH-02.md).

## Evidencia vigente y regresiones

| Objeto | Evidencia final | Qué acredita |
|---|---|---|
| MAT-01 focal | 18 escenarios satisfactorios; dos episodios previos reproducidos en RC1 | Conservación, ramas concurrentes, límites de undo, cierre temprano, replay y fallos de almacenamiento. |
| Claros | 32 grupos de regresión satisfactorios | Recorridos existentes, foco/selección, referencias, retirada, formatos anteriores, exportación e historial. |
| Recuperación por interfaz | 5 contracasos satisfactorios | Descargas simultáneas de originales, reintento y lectura del historial tras fallo. |
| Cabecera | 53 aserciones; 14 condiciones | Geometría renderizada, contenido, contador, teclado y región próxima de recuperación. |
| Instrumentos | 23 escenarios y cotejo adicional de 10 comprobaciones | Selección de ejecutable, errores y cierre; doce grupos del recorrido principal PULSO. |
| Recuperación intelectual | 166 comprobaciones | Preservación y rutas que sostienen la lectura semántica explícita. |

Estos números tienen unidades diferentes y no se suman como una tasa global de calidad. Cinco estados de Claros no presentaron violaciones automáticas de axe; cuatro dejaron contraste como comprobación incompleta. Esto no equivale a una auditoría de accesibilidad completa. Los fallos inyectados delimitan el mecanismo; no acreditan un corte físico de energía, disco o sistema operativo.

Los resultados conservan fuentes, runners, logs, capturas, exportaciones y trazas pertinentes. Los hashes de las fuentes al principio y al final se cotejan con la candidata entregada. Las corridas intermedias no se borran: se distinguen errores de espera del instrumento, una pérdida de acceso al journal ilegible detectada durante el trabajo y una mejora preventiva de separación de avisos detectada por inspección. Las pruebas finales repiten los recorridos afectados. No se reutiliza el éxito de una versión intermedia para la fuente final sin identificarlo.

## Patrimonio, ejercicios y oportunidades no bloqueantes

El ZIP M3 recibido mide 76.388.204 bytes y su SHA-256 es `cd1a7561f9cb10d63f282d1106c57ec3590ce2af231b03c54ebe937dda5e443d`. Se comprobaron sus 443 entradas de manifiesto. Se preserva completo mediante partes verificables, sin modificar informes, scripts, ejercicios o evidencias originales. El [índice del original](audit-original/manifest.json) permite reconstruir exactamente esos bytes.

LINTERNA y la variante perfeccionada independiente de Claros permanecen dentro de ese expediente. No se importan como nuevas realizaciones candidatas. EX-01 se mantiene asociado exclusivamente a LINTERNA; corregir ese ejercicio no se convierte en requisito de cierre de RC2. Las nuevas capturas y pruebas se identifican como trabajo del constructor.

Se examinaron las oportunidades de jerarquía auxiliar y refinamiento material. La cabecera obtiene una mejora positiva localizada: conserva la lectura de la nota en estrecho y mantiene contador y acceso juntos. Las observaciones sobre etiquetas, huellas, ritmo y presencia de la hoja no justifican una nueva dirección general. Se preservan la identidad editorial de Claros y el carácter instrumental de PULSO. La comparación independiente muestra también costes de altura, simultaneidad y marcos; no se adopta una variante por rutina. [Decisión material documentada](header/material-opportunities.md).

La profundidad tecnológica desigual y la menor demostración de perfeccionamiento artístico positivo conservan su estatuto de reservas de alcance/evidencia. Esta resolución profundiza persistencia y mecanismos de reproducción donde hay un defecto probado. No fabrica aplicaciones adicionales para convertir cobertura documental en demostración experimental.

## Distribución y comprobación independiente

La entrega distingue tres objetos. La distribución operativa conserva localmente las cinco especializaciones, las doce referencias próximas, los seis capítulos aplicados, las 42 unidades y las dependencias intelectuales reales. El expediente de desarrollo conserva además el trabajo de construcción, evidencia histórica y nueva, y el original M3 completo. El expediente reducido reúne los originales y resultados discriminantes, fuentes exactas y comandos para reproducir desde el commit fuente; es un dossier de cierre, no otra instalación autónoma.

La separación no mutila los recursos para obtener un ZIP mínimo. La clausura de enlaces de los recursos intelectuales intactos obliga a conservar parte de la evidencia histórica también en el perfil operativo. Esa evidencia mantiene su fecha y versión. Se excluyen del operativo el archivo M3 y las nuevas matrices de desarrollo que no son dependencias de uso. Los recibos de construcción/extracción verifican inventario, bytes, hashes y recursos locales de cada distribución. La [política de distribución](distribution/README.md) explica los perfiles y su reproducción.

La rama local de resolución parte exactamente de RC1 y no modifica main. Los commits de fuente y de entrega tienen responsabilidades distintas y el recibo de entrega identifica sus relaciones. Un bundle transporta esos commits para poder verificarlos e importarlos sin depender de una publicación todavía no autorizada. El [recorrido de cierre](CLOSURE.md) pide al auditor confirmar los cinco hallazgos y las regresiones próximas; no requiere una nueva auditoría integral del patrimonio ya valorado favorablemente.

## Publicación detenida por la revisión automática

La revisión automática rechazó `github_create_blob` para una captura de evidencia. Su motivo fue que la condición del encargo —destino concreto autorizado— no aportaba autorización explícita suficiente para publicar las fuentes y el expediente potencialmente no público en este repositorio público. La comprobación de propiedad y permisos del conector no se consideró equivalente a esa autorización. El [recibo](publication-status.json) registra la acción y su alcance.

Se detuvieron las cargas inmediatamente, sin reintentos por otra vía. Antes del rechazo se habían aceptado siete blobs inmutables de evidencia; no se creó ningún árbol, commit ni referencia remota, y el ZIP M3 no se subió. No hay candidata RC2 publicada por este trabajo. Se completa la construcción local, los paquetes, su integridad y el transporte Git antes de solicitar la confirmación. La única autorización pendiente consiste en publicar **esta entrega concreta**, con fuentes y evidencias RC2 y el expediente M3 original, en `yaboula/VALIRIS-CREATIVE-ENGINE`, rama nueva `realization/rc2-audit-resolution`, manteniendo main y las ramas históricas intactas.

## Pendientes que permanecen pendientes

OBS-01 conserva la discrepancia observada y su causalidad pendiente. TI-04 conserva la captura anómala y su causa no aislada. Una ejecución favorable nueva no elimina ninguna de las dos. Las limitaciones audiovisuales siguen siendo límites de lo observado; no se afirma escucha o percepción continua que no ocurrió.

La activación nativa del anfitrión, la eficacia comparativa con/sin VALIRIS, la recepción con personas, lectores de pantalla reales, dispositivos físicos y otros motores no se acreditan con este cierre. Los stacks sólo documentados no pasan a considerarse ejecutados. Estos pendientes no se reetiquetan como defectos probados de RC2 ni como éxitos por continuidad retórica.
