# Adaptadores tecnológicos

Elegir un adaptador por la relación material que necesita realizarse. Los once nombres de Misión 1 siguen disponibles: **CSS, JavaScript, TypeScript, React, Next.js, Tailwind CSS, shadcn/ui, Radix UI, Motion, Storybook y Playwright**. HTML y APIs web aportan la base semántica y operativa; no constituyen una especialización adicional.

| Pregunta de construcción | Recurso | Tecnologías |
|---|---|---|
| ¿Cómo sostener composición, entrada, estado y URL con la plataforma? | [Nativo web](native-web.md) | HTML, CSS, JavaScript, Pointer Events, History, almacenamiento |
| ¿Cómo conservar diferencias de estado e identidad al renderizar? | [Tipos y React](typed-react.md) | TypeScript, React |
| ¿Dónde ejecutar, qué serializar y cuándo cambia una copia? | [Frontera de servidor](next-server.md) | Next.js |
| ¿Cómo dar forma propia manteniendo contratos de una primitiva? | [Estilo y primitivas](styling-primitives.md) | Tailwind CSS, shadcn/ui, Radix UI |
| ¿Cómo ligar estado, gesto y presentación interrumpible? | [Movimiento](motion.md) | Web Animations, Motion |
| ¿Cómo ejecutar y conservar evidencia pertinente? | [Observación](observation.md) | Playwright, Storybook, navegador, capturas y trazas |
| ¿Cómo estudiar una implementación pequeña y comprobable de continuidad? | [Ejemplos](examples/continuity.mjs) y [pruebas](examples/continuity.test.mjs) | JavaScript ESM; almacenamiento, carreras, undo, cálculo residual y regla/excepción |

## Contrato de uso

Identificar manifiesto, lockfile, configuración, código efectivo y destino antes de copiar una API. Cada adaptador distingue conocimiento heredado, comprobación documental puntual y ejecución. **Una API documentada no acredita instalación; una instalación no acredita lanzamiento; un lanzamiento no acredita que el recorrido observado funcione.** Tampoco la lectura de esta colección concede red, navegador, audio, persistencia o permiso de despliegue.

La construcción de Misión 2 conserva el expediente de Misión 1 intacto. Los adaptadores desarrollan recetas de integración y ejemplos propios a partir de sus capítulos 03/04/05/06. Las consultas nuevas se limitaron a dudas concretas de API, versión y runtime. Cada receta debe ajustarse al proyecto; no actualizar dependencias por reflejo para hacerla coincidir con una web de documentación.

## Estado y alcance

El registro de [autoría de ingeniería](../evidence/authoring-engineering.md) identifica las fuentes consultadas, el runtime comprobado y las ejecuciones de ejemplos. El expediente de evidencia de los casos identifica qué se ejecutó realmente en la aplicación. Los fragmentos de React, Next, Tailwind, Radix, Motion y Storybook son **ejemplos de integración documentados, no certificaciones de esos stacks**. El código JavaScript pequeño tiene pruebas ejecutadas con alcance acotado; la realización visual y temporal requiere además aplicación, recorrido y observación.

Cuando falte una herramienta, elegir una alternativa que preserve la operación dentro del encargo, o declarar qué afirmación queda sin observar. Un paquete serverless de navegador puede servir a un laboratorio local autorizado si se instala desde su fuente habitual y se verifica su ejecución; no se convierte en dependencia del producto ni en capacidad implícita de la skill. No evadir restricciones del entorno para obtener cobertura nominal.

## Ejecutar los ejemplos de ingeniería

Desde la raíz del repositorio:

```bash
node --test realization-engine/mission-02/adapters/examples/continuity.test.mjs
```

Son quince escenarios adversos sobre un formato reducido. Verifican identidad, desconocimiento y recuperación; no incluyen un servicio remoto ni afirman operabilidad de una UI. Para integrarlos, importar sólo lo que corresponde y conservar las precondiciones. Evitar convertir los ejemplos en un framework obligatorio.
