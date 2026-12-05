# Autoría y comprobación de Ingeniería de realización

**Misión 2 · 3 de diciembre de 2026 · revisión interna de construcción.** Este registro identifica qué conocimiento se convirtió en recursos operativos y qué se ejecutó. No es una auditoría independiente ni acredita por sí solo calidad de las aplicaciones de la colección.

## Alcance escrito

Se construyeron `skills/valiris-ingenieria-realizacion/SKILL.md`, sus metadatos de interfaz y tres recursos próximos: estado/recuperación, representaciones computacionales y render/rendimiento. Se escribieron siete recursos de adaptadores, un módulo reducido de continuidad con trece pruebas y un helper de presentación temporal con prueba en navegador. No se modificaron fuentes de Misión 1, patrimonio histórico, Creative Engine, otras ramas ni exposición de skills personales.

La especialización incorpora oficio en el propio núcleo: identidad y autoridad, estado causado, políticas de concurrencia, persistencia versionada, recuperación semántica, integración geométrica, representación/cálculo, coste y exposición. Los recursos profundizan decisiones que no caben cerca del inicio sin saturar. No se pide recorrer todas las referencias antes de una intervención local.

## Lectura y transformación intelectual

Se leyeron la orientación AGENTS.md, arquitectura recomendada, frontera Creative/Realization, capítulos aplicados 03/04 y los capítulos históricos completos de operaciones/continuidad, representaciones/computación y agencia compartida. Los imperativos históricos se interpretaron con el mandato actual: Realization está autorizado para construirse en la rama y área indicadas.

| Patrimonio | Transformación operativa próxima | Ejemplo/observación disponible | Límite conservado |
|---|---|---|---|
| RE-O01 | Causa de estado; copia válida con actualización fallida; desenlace desconocido | Lectura y escritura del formato pequeño; fallo de almacenamiento distinguido de ausencia | No acredita backend ni permisos remotos. |
| RE-O02 | ID de entidad separado de posición, propietario y selección | Formato validado; movimiento/undo mantienen selectedId | UI completa necesita recorrido propio. |
| RE-O03 | Undo localizado con revisión por elemento | Deshacer A conserva B; cambio posterior de A produce conflicto | No implementa undo colaborativo ni revierte efectos externos. |
| RE-O04 | Alcance de transferencia y formato; local frente a copia compartida | Contratos de persistencia y navegación | No se implementó portapapeles rico ni servicio de transferencia. |
| RE-O05/O06 | Regla, ámbito, excepción y revisión del origen | `durationFromRule` conserva excepción y detecta origen cambiado | Regla de duración reducida, sin solver de restricciones. |
| RE-O07/O08 | Retorno con causa, vigencia de memoria, separación de proyección/autoridad | Recursos de continuidad y reconstrucción | No se atribuye comprensión a actividad; no se construyó storylet engine. |
| RE-C01/C02 | Modelo/transformación/superficie; escala, denominador y acceso | Recursos de representación, nativo web y render | Sin umbral universal DOM/SVG/Canvas/WebGL ni eficacia cognitiva demostrada. |
| RE-C03/C04 | Evidencia/posición separadas; argumento y cifra de misma revisión | Recetas de referencias versionadas y propagación textual | No se declara modelo empírico validado. |
| RE-C05/C06 | Dependencias conjuntas, semillas y comparación de modelos | Ejemplo exacto de parejas conservadas en recurso | Sin inferir probabilidades de perspectivas cualitativas ni validez causal. |
| RE-C07 | Construcción, entradas y fijaciones frente a preset | Procedimiento de extracción y caso cambiado de contexto | No se construyó un extractor general de operaciones. |
| RE-C08 | Expresión residual, término conocido, hueco e instancia contextual | `evaluateDuration` y pruebas de 12 + hueco, contextos distintos, ausencia y dominio | Sólo suma de minutos no negativos; sin condicionales, efectos ni lenguaje completo. |
| RE-C09 | Candidatos inversos con causa, alcance y fijaciones | Ejemplo inicio/pausa/regla con consecuencias diferentes | No solver ejecutado ni recuperación del procedimiento verdadero de una imagen. |
| RE-A01–A05 | Referencia versionada, vigencia de respuestas, paquete, condición y práctica | Recursos operativos sobre frontera de autoridad y compatibilidad | Sin colaboración humana observada; convergencia no se llama acuerdo. |
| Capítulos aplicados 03/04 | Arquitectura de estado/render y once tecnologías | Núcleo, tres referencias, siete adaptadores y ejemplos | APIs documentadas distinguidas de stacks ejecutados. |
| Relaciones con capítulos 01/02/05/06 | Geometría, acceso, tiempo y evidencia en la misma capacidad | Contratos con especializaciones y helper temporal | No reemplaza oficio visual, interacción ni diagnóstico causal por ingeniería. |

## Consulta tecnológica nueva, delimitada

Se consultaron únicamente dudas necesarias para escribir adaptadores y resolver un bloqueo real de ejecución. La investigación general de Misión 1 no se repitió. Las siguientes son fuentes primarias; las recetas de integración y ejemplos son elaboración propia.

| Fuente | Cuestión verificada el 3 de diciembre de 2026 | Estado |
|---|---|---|
| [React: preservar estado](https://react.dev/learn/preserving-and-resetting-state) | Posición, tipo y clave; página mostraba v19.3 | Documentación; stack React no ejecutado. |
| [TypeScript: narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) | Discriminantes/exhaustividad; tipos no validan por sí solos frontera | Documentación; no compilador TS instalado para estos ejemplos. |
| [Next: caching](https://nextjs.org/docs/app/getting-started/caching) | Modo Cache Components separado de anterior; página App Router v16.5.0 | Documentación; servidor Next no ejecutado. |
| [Next: revalidating](https://nextjs.org/docs/app/getting-started/revalidating) | Diferencia entre actualización de etiqueta inmediata y stale-while-revalidate | Documentación; ejemplo exige contratos de dominio del proyecto. |
| [Tailwind: theme](https://tailwindcss.com/docs/theme) | `@theme` y variables/utilidades; página v4.3 | Documentación; build Tailwind no ejecutado. |
| [shadcn/ui](https://ui.shadcn.com/docs) | Código modificable y distribución; inspección de base efectiva | Documentación; componente de terceros no instalado. |
| [Radix: composición](https://www.radix-ui.com/primitives/docs/guides/composition) | `asChild`, paso de props y ref, elemento operable | Documentación; stack Radix no ejecutado. |
| [Motion values](https://motion.dev/docs/react-motion-value) | Valor/velocidad, actualizaciones visuales y ruta `motion/react` | Documentación; Motion no instalado. |
| [Motion reduced motion](https://motion.dev/docs/react-use-reduced-motion) | Preferencia dinámica y adaptación de presentación | Documentación; alternativa nativa ejecutada en helper. |
| [MDN animate](https://developer.mozilla.org/en-US/docs/Web/API/Element/animate) | Animación nativa con control explícito | Helper propio ejecutado en Chromium. |
| [Storybook interactions](https://storybook.js.org/docs/writing-tests/interaction-testing) | Página v11, CSF4/CSF3, canvas, userEvent y expect | Documentación; Storybook no ejecutado. |
| [Playwright Python traces](https://playwright.dev/python/docs/trace-viewer) | Registro y lectura de trazas | API comprobada documentalmente; los casos aportan trazas propias cuando se ejecutan. |
| [Sparticuz Chromium](https://github.com/Sparticuz/chromium) | Paquete Linux headless con binario incluido; uso con Playwright | Instalación, lanzamiento, click y captura ejecutados. |

## Runtime: de archivo disponible a operación ejecutada

El comando `chromium --version` falló porque `/usr/bin/chromium` intentó ejecutar `/usr/lib/chromium/chromium`, inexistente. Se comunicó el hallazgo al agente integrador; existencia del wrapper y de Playwright no se registró como capacidad de navegador.

Ante los bloqueos descritos por el integrador sobre la descarga habitual y acceso del browser externo, se ensayó una alternativa legítima y autónoma: paquete oficial `@sparticuz/chromium@158.0.0` desde `https://registry.npmjs.org/@sparticuz/chromium/-/chromium-158.0.0.tgz`, instalado en directorio auxiliar de scratch con `--ignore-scripts --no-audit --no-fund`. No se modificó configuración de permisos, controles de red ni binarios del sistema. El lockfile auxiliar conserva integridad del paquete.

| Componente | Dato observado |
|---|---|
| Node | v24.22.3 |
| Playwright Node | 1.62.1 |
| Playwright Python | 1.62.0 instalado; no se deduce ejecución del browser de ese dato |
| Paquete de navegador | @sparticuz/chromium 158.0.0 |
| Browser lanzado | Chromium 158.0.8127.0 |
| Path de esta sesión | `/tmp/chromium`, devuelto por la extracción del paquete; efímero |
| Lanzamiento utilizado en prueba final | `chromium.launch({executablePath:'/tmp/chromium',headless:true})`, sin args adicionales |
| Operación smoke | HTML propio, botón localizado por rol, click, estado esperado, captura |
| Observación visual smoke | Captura inspeccionada: titular, botón y texto «Interacción ejecutada» visibles |

La primera prueba siguió `chromium.args` del ejemplo serverless. Se realizó inmediatamente otra sin esos flags y funcionó; ésa es la configuración recomendada para las realizaciones locales. No se requiere desactivar seguridad web mediante los argumentos del paquete. Los archivos auxiliares de smoke no son el deliverable artístico ni un caso representativo de excelencia; sólo acreditan ejecución local. El integrador conserva los resultados relevantes en el expediente general.

## Ejemplos de ingeniería ejecutados

`node --test realization-engine/mission-02/adapters/examples/continuity.test.mjs`: **13 pruebas, 13 aprobadas, 0 fallos** en Node 24.22.3. Comprueban recuperación local, formato futuro/dañado, IDs duplicados, selección huérfana, número inválido, error de almacenamiento, lectura que llega tarde ignorando abort, vigencia de un resultado ya resuelto antes de aplicarlo, cancelación, error vigente, undo localizado, conflicto posterior, residual con contexto y regla/excepción. No comprueban servidor ni UI de aplicación.

`VALIRIS_BROWSER_PATH=/tmp/chromium node --test realization-engine/mission-02/adapters/examples/motion-position.test.cjs`: **1 prueba integrada, aprobada** con recorrido de animación, retarget, preferencia dinámica y limpieza. El módulo servido por HTTP fue el archivo de distribución, no una copia reescrita dentro del test.

Salida de la medida temporal de esa ejecución:

```json
{"browser":"158.0.8127.0","interruption":{"before":{"target":200,"renderedX":20.1966,"active":true,"reduced":false},"after":{"target":30,"renderedX":20.1966,"active":true,"reduced":false}},"reduced":{"target":90,"renderedX":90,"active":false,"reduced":true},"disposal":"disposed"}
```

La igualdad medida comprueba continuidad de posición al retarget en esa ejecución. No acredita continuidad de velocidad, cualidad expresiva ni sensación en dispositivo físico. El helper declara esa limitación y se restringe a una capa de traslación horizontal sin transformaciones ajenas.

## Revisión crítica propia y correcciones

Se separaron resultados `absent`, `invalid`, `unsupported` y `unavailable` para impedir que una recuperación fallida se tratara como documento vacío. Se localizó undo por entidad/revisión en lugar de restaurar snapshot global, y se comprobó que preserva cambios de otro objeto. La expresión residual retiene término conocido y contexto por instancia; valores nulos/negativos no se convierten en duración completa. La lectura reemplazable conserva un token aunque la dependencia ignore cancelación.

La adaptación temporal registra que conserva posición pero no velocidad; evita declarar un muelle o continuidad física que no implementa. La reducción de movimiento se atiende durante la ejecución, no sólo en el arranque. La revisión de código localizó además que una preferencia cambiada antes de la primera orden podía reiniciar una traslación inicial no nula: se inicializó el objetivo desde la posición renderizada y se amplió la prueba con posición inicial 14 px. Se probó limpieza y se impide reutilizar una instancia descartada.

La revisión de la query añadió una comprobación de vigencia inmediatamente antes de aplicar un resultado, porque éste puede haberse resuelto y quedar pendiente de uso cuando empieza otra lectura. La prueba final conserva el resultado A, inicia B y verifica que A ya no es vigente; no basta con cancelar sólo las peticiones todavía activas.

Se revisaron ejemplos de integración para no presentar servicios imaginados como APIs existentes: autenticación/repositorio en Next, componente de Storybook y funciones de render del ejemplo nativo quedan nombrados como contratos que el proyecto debe aportar. En el ejemplo de escritura, el ID de usuario autenticado se aplica después del objeto de edición para no permitir que el dato de entrada lo sustituya.

## Límites relevantes para auditoría

La profundidad de recursos no equivale a dominio empírico demostrado de todos los stacks. React/Next/TypeScript/Tailwind/shadcn/Radix/Motion/Storybook permanecen en estado documental en esta autoría. El ejemplo de continuidad es deliberadamente reducido; no es un sistema multiusuario, almacén universal, solver inverso ni lenguaje de cálculo completo. Las realizaciones del expediente y sus evidencias, además de revisión independiente, deben juzgar la contribución efectiva de la colección sobre tareas diversas.

Los enlaces compartidos y la distribución autocontenida los integra el agente principal. La verificación final debe resolver sus rutas en el paquete real, registrar las lecturas utilizadas y conservar la distinción entre disponibilidad, descubrimiento, carga, ejecución, observación y persistencia. No se instala silenciosamente esta candidata en el catálogo personal del propietario.
