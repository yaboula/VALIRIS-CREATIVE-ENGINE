# Playwright, Storybook y observación material

Elegir el instrumento por la afirmación que debe comprobarse. Ejecutar una acción, observar su presentación, medir su tiempo y juzgar su cualidad artística son actos distintos. Base: capítulos aplicados 03/04/06 y RE-E01–E07. Este adaptador ofrece mecanismos; el agente sigue siendo responsable de examinar los resultados.

## Verificar la cadena de capacidad

| Hecho | Cómo establecerlo | Qué todavía falta |
|---|---|---|
| Disponibilidad | Herramienta expuesta o paquete instalado | Que tenga browser/servicio y permiso pertinente. |
| Descubrimiento | Localizar entrada, ruta y contrato | Leer su contenido o ejercer su conocimiento. |
| Carga | Abrir skill/recurso con la pregunta pertinente | Aplicarlo en decisiones materiales. |
| Ejecución | Lanzar proceso y completar operación real | Observar el resultado apropiado. |
| Observación | Inspeccionar render, recorrido, traza, vídeo o escucha | Generalizar a otros dispositivos o personas. |
| Persistencia | Guardar fuente, revisión y evidencia; verificar destino | Que otro entorno pueda reproducir con sus propias capacidades. |

En la construcción de Misión 2, el wrapper `/usr/bin/chromium` existía sin su binario. Playwright instalado no resolvía esa ausencia. Se obtuvo un runtime local por una instalación ordinaria de `@sparticuz/chromium@158.0.0` desde NPM, con scripts de instalación desactivados, y se verificó lanzamiento, interacción y captura. Se comprobó además lanzamiento con **defaults de Playwright, sin añadir los flags serverless del paquete**. Ese hallazgo permite pruebas locales en esta sesión; no acredita un dispositivo físico ni una instalación automática para quien utilice la colección. Detalles en [autoría de ingeniería](../evidence/authoring-engineering.md).

## Ejecutar una aplicación local con Playwright

Usar el navegador instalado y compatible del proyecto siempre que exista. Un path que se detecta no basta: probar lanzamiento y una acción. La plantilla Python siguiente presume que el proyecto sirve su aplicación, que el runtime ofrece `playwright` y que `VALIRIS_APP_URL` señala el recorrido correcto. Los nombres de controles deben ajustarse a la UI real.

```python
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

evidence = Path('observation-output')
evidence.mkdir(exist_ok=True)
with sync_playwright() as p:
    options = {'headless': True}
    if os.environ.get('VALIRIS_BROWSER_PATH'):
        options['executable_path'] = os.environ['VALIRIS_BROWSER_PATH']
    browser = p.chromium.launch(**options)
    context = browser.new_context(viewport={'width': 1280, 'height': 800},
                                  reduced_motion='no-preference')
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    try:
        page = context.new_page()
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(os.environ['VALIRIS_APP_URL'], wait_until='domcontentloaded')
        note = page.get_by_role('textbox', name='Nota de la pieza')
        note.fill('Conservar este borrador')
        page.get_by_role('button', name='Guardar en este navegador').click()
        expect(page.get_by_role('status')).to_contain_text('Guardado')
        page.reload()
        expect(note).to_have_value('Conservar este borrador')
        assert not errors, errors
        page.screenshot(path=str(evidence / 'restored.png'), full_page=True)
    finally:
        context.tracing.stop(path=str(evidence / 'trace.zip'))
        context.close()
        browser.close()
```

La plantilla sigue acción → efecto → continuidad y conserva traza incluso si falla. No acredita servicio remoto, contenido no recorrido ni buen criterio visual. Si la UI declara guardar localmente, esa es la garantía a probar; no convertir la misma prueba en demostración de sincronización. No usar `force=True` para eludir una superposición que impide actuar y después concluir operabilidad.

La documentación primaria de [trazas Python](https://playwright.dev/python/docs/trace-viewer), consultada puntualmente, describe `context.tracing` y examen de acciones/estados. Las trazas son evidencia de la ejecución registrada; revisar el contexto de la acción y sus efectos, no sólo que el runner terminó. Los métodos y contratos de locators se conservan también en las [fuentes de Misión 1](https://playwright.dev/docs/locators).

## Captura, temporalidad y comparación

Para una comparación estática, fijar datos, viewport, escala de dispositivo, navegador, fuente, tema y estado. Registrar si se esperaron fuentes o se desactivaron animaciones; esa estabilización cambia la pregunta. Una screenshot tomada antes de cargar el activo decisivo no demuestra la composición final, pero puede ser relevante para primera aparición.

`toHaveScreenshot` de Playwright Test utiliza estabilización y, por defecto, desactiva animaciones; el patrimonio de Misión 1 verificó que adelanta las finitas y trata las infinitas de otra forma. No usar su aprobación para acreditar cualidad de movimiento. El `page.screenshot` básico de Python/JS no debe confundirse con esa aserción. Fuente heredada: [PageAssertions](https://playwright.dev/docs/api/class-pageassertions).

Para temporalidad, conservar un recorrido con tiempo: grabación de vídeo si el runtime lo permite, secuencia de frames con timestamps, o reproducción observada y medidas de propiedades. Asegurar que animaciones siguen activas. Una secuencia discreta puede localizar un salto; no equivale por sí sola a sensación continua. Registrar interrupción, inversión, pausa, regreso y reducción de movimiento cuando sean pertinentes. El test [motion-position.test.cjs](examples/motion-position.test.cjs) mide posición antes/después de retarget y reducción dinámica; no emite un juicio artístico.

Antes/después significa conservar originales asociados a sus revisiones y condiciones, no recrear el «antes» después del arreglo. Comparar las regiones relevantes y explicar qué cambió. Un diff de píxeles detecta diferencia; el agente juzga si protege o deteriora la cualidad. No elevar tolerancia, actualizar baseline o enmascarar región para silenciar un cambio no explicado.

## Acceso, rendimiento y límites del laboratorio

Probar con teclado recorrido, acción y retorno. Un locator por rol verifica un contrato útil, pero no es prueba de lector de pantalla ni conformidad completa. Si se usa axe, registrar versión, reglas y superficie analizada; cero incidencias no acredita accesibilidad total. Emular móvil cambia viewport y algunas capacidades, no reproduce un teléfono físico ni su ergonomía. Comprobar zoom, reflow, touch, teclado virtual o asistencia cuando el entorno lo permita y la afirmación lo necesite.

Para rendimiento, registrar tiempos y condiciones de una operación concreta. Usar `performance`/trazas para diferenciar manejador, render y presentación cuando el instrumento lo permita. Una muestra local caliente no es INP de campo; una media de pocos frames no acredita fluidez universal. Mantener el coste de instrumentación y grabación entre límites. Investigar un coste con efecto en el encargo y terminar al resolverlo suficientemente.

Capturar error de consola, request fallida o estado interno ayuda al diagnóstico causal. No sustituir la acción con una mutación directa del store cuando la afirmación es que el usuario puede realizarla. Una fixture puede preparar un caso difícil; la prueba debe recorrer el mecanismo relevante desde esa preparación.

## Storybook: estados reproducibles que permiten juicio

Usar stories cuando un componente tiene estados sustantivos y reproducirlos ahorra trabajo real. Ejemplos: contenido largo, foco bajo overlay, error que conserva edición, densidad alta, variante de dirección. Evitar una cuota de variantes que reproduce la misma implementación.

La consulta puntual mostró documentación Storybook 11, con CSF 4 y CSF 3. Conservar el formato del proyecto y verificar framework/addon antes de introducir imports. Este fragmento utiliza CSF 3 y presupone un `Editor` con `initialNote` y `save` como contrato propio:

```tsx
import type { Meta, StoryObj } from '@storybook/react-vite';
import { expect } from 'storybook/test';
import { Editor } from './Editor';

const meta = { component: Editor } satisfies Meta<typeof Editor>;
export default meta;
type Story = StoryObj<typeof meta>;

export const FailedSavePreservesDraft: Story = {
  args: { initialNote: '', save: async () => ({ kind: 'failed', reason: 'Sin conexión' }) },
  play: async ({ canvas, userEvent }) => {
    const note = canvas.getByRole('textbox', { name: 'Nota' });
    await userEvent.type(note, 'Un detalle que debe sobrevivir');
    await userEvent.click(canvas.getByRole('button', { name: 'Guardar' }));
    await expect(note).toHaveValue('Un detalle que debe sobrevivir');
    await expect(await canvas.findByText('Sin conexión')).toBeVisible();
  },
};
```

La story modela un fallo previsto; no demuestra desconexión de un backend real. Si la latencia importa a la pregunta, hacerla representativa y controlada. Si el componente abre un portal fuera del canvas, localizar el contenido en el ámbito efectivo sin eludir su contrato. Una story que renderiza no prueba continuidad entre rutas ni recepción artística. [Interacciones Storybook](https://storybook.js.org/docs/writing-tests/interaction-testing).

## Runtime opcional de laboratorio

Cuando el proyecto no proporciona un browser ejecutable y el entorno permite instalar paquetes, se puede preparar un directorio auxiliar de Node, instalar `@sparticuz/chromium@158.0.0` desde el registro habitual, importar el paquete y solicitar `await chromium.executablePath()`. La prueba de esta misión usó Node 24.22.3 y Playwright Node 1.62.1; el binario reportó Chromium 158.0.8127.0. El [proyecto oficial](https://github.com/Sparticuz/chromium) documenta empaquetado headless para Linux y uso con Playwright. No es un navegador con interfaz visible ni una validación de otras plataformas.

Con el path **realmente devuelto**, probar:

```js
const browser = await playwright.chromium.launch({
  executablePath: browserPath, headless: true,
});
```

No añadir automáticamente todos los flags serverless: la prueba de Misión 2 funcionó sin ellos. Conservar versión, lockfile, procedencia y resultado del lanzamiento. Si la instalación o ejecución está bloqueada, no alterar controles del entorno; declarar qué evidencia no puede producirse y continuar las partes independientes. La distribución intelectual no instala este runtime ni promete su disponibilidad futura.

Para ejecutar el ejemplo de presentación, con Playwright y navegador disponibles:

```bash
VALIRIS_BROWSER_PATH=/ruta/real/del/browser node --test realization-engine/mission-02/adapters/examples/motion-position.test.cjs
```

En una distribución extraída, ajustar el prefijo del comando a su raíz. Guardar evidencia en el destino autorizado del proyecto y verificar que otro tramo puede localizar fuente, condiciones y resultado. Un enlace en un informe no acredita que el archivo se haya persistido.
