# Construcción de Interacción y acceso / Movimiento y medios temporales

**Misión 2 · 3 de diciembre de 2026.** Registro de autoría y comprobación técnica localizada. No sustituye las realizaciones efectivas integradas, la observación artística ni la auditoría independiente del expediente.

## Resultado construido

Dos núcleos con oficio constitutivo dentro de `SKILL.md`, dos recursos próximos por especialización y metadata de descubrimiento. Ambos permiten entrada local o realización completa, conservan el agente activo y se integran en el mismo objeto con visual, ingeniería y diagnóstico. No crean una secuencia universal, una infraestructura multiagente o una memoria automática.

| Paquete | Núcleo | Recursos próximos |
|---|---|---|
| [Interacción y acceso](../skills/valiris-interaccion-acceso/SKILL.md) | Referente, estados causales, foco/selección/previsualización/compromiso, descubribilidad, modalidades, recuperación, adaptación y agencia | [Operaciones y continuidad](../skills/valiris-interaccion-acceso/references/operations-and-continuity.md); [Acceso y entrada](../skills/valiris-interaccion-acceso/references/access-and-input.md) |
| [Movimiento y medios](../skills/valiris-movimiento-medios/SKILL.md) | Semántica temporal, modelos, interrupción, coreografía, motivos, apertura, layout, acceso, sonido y observación | [Mecánica temporal](../skills/valiris-movimiento-medios/references/temporal-mechanics.md); [Composición y medios](../skills/valiris-movimiento-medios/references/composition-and-media.md) |

Los núcleos tienen aproximadamente 2.162 y 2.151 palabras en esta revisión de autoría; los recursos desarrollan condiciones y mecanismos que no conviene repetir completos al activar. No se usa un límite de tamaño como prueba de calidad. Se corrigieron enlaces profundos para que la lectura operativa pase por el índice común, conservando rutas relativas dentro del paquete.

## Lectura y aprovechamiento del patrimonio

Leídos: `AGENTS.md`; recomendación arquitectónica y frontera Creative/Realization de Misión 1; capítulos aplicados 02 y 05 completos; históricos de tiempo, operaciones y agencia compartida completos (RE-T01–T06, RE-O01–O08, RE-A01–A05). El encargo vigente autoriza construir Realization; los antecedentes históricos no reactivan sus antiguas secuencias ni Creative Behavior.

| Patrimonio | Transformación constitutiva o próxima | Materialización concreta propuesta |
|---|---|---|
| RE-O01 | Transición por causa, referencia, condición y efecto | Modelo de publicación por revisión; señal pendiente no gobernada por animación. |
| RE-O02 | Separar entidad, vista, ámbito, foco, selección y compromiso | Atlas con destino estable; inspector fijado; retorno por referencia, no índice. |
| RE-O03 | Unidad semántica y recuperación con dependencias | Agrupar arrastre; inversa sobre vínculo; distinguir compensación de deshacer. |
| RE-O04 | Transferencia según autonomía, vínculo y capacidad | Tabla de imagen/datos/copia/referencia y degradaciones explícitas. |
| RE-O05 | Operación persistente con excepciones y versión de origen | Preparación de entrevistas que conserva silencios locales y detecta referencias invalidadas. |
| RE-O06 | Fijaciones y correspondencia continua | Distinguir valor, proporción e intervalo; gesto directo; alternativas de recorrido. |
| RE-O07 | Oportunidad, sugerencia y elección; memoria con causa | Invalidación de condiciones, rama opcional no supuesta, ausencia legítima de actividad. |
| RE-O08 | Recomposición y promesa efectiva | Ensayo/publicación; receta frente a resultado autónomo; costes desplazados. |
| RE-A01 | Respuesta con referencia temporal reparable | Anotación de fragmento/versionado y reconstrucción tras corte. |
| RE-A02 | Aceptación de paquete y alcance | Distinguir cambios materiales de cosméticos; convergencia no igualada a acuerdo. |
| RE-A03 | Expectativa, condición observada y consecuencia asumida | Fuente/momento del recuento y versión de rama aceptada. |
| RE-A04 | Mediación entre perspectivas con funciones distintas | «Disponible» por prácticas; no traducir aporte de datos en tarea asignada. |
| RE-A05 | Continuidad de obras, prácticas y mantenimiento | Compatibilidad semántica, salida y retiro de extensiones. |
| RE-T01 | Cuatro hechos temporales y autoridad independiente | Retargeting de presentación sin adjudicar éxito al callback. |
| RE-T02 | Materia sonora y límite de escucha | Corte, silencio, envolvente y fundido condicionado por correlación; sin presets de mastering. |
| RE-T03 | Motivo reconocible y cambio de papel | Aproximación/retirada/huella; transferencia a tipografía y recontextualización. |
| RE-T04 | Encuentros entre voces | Partitura breve de permanencias, coincidencias e independencia. |
| RE-T05 | Apertura que conserva relaciones | Entrada tardía, prolongación, interrupción y salidas con función material. |
| RE-T06 | Acceso al recorrido | Pausa, pasos, posición y comparación; límite de equivalencia de un valor final. |
| M1 conocimiento 02 | Técnicas de descubribilidad, semántica y acceso | Gesto con tres entradas y una orden; geometría, foco, formularios y estados veraces. |
| M1 conocimiento 05 | Modelos y observación del tiempo | Interpolación/muelle/inercia, FLIP, scroll, relojes y separación de evidencias. |

Esta correspondencia identifica cambios de oficio en la colección; no presenta cada unidad como comportamiento experimentalmente demostrado. Las capacidades avanzadas de negociación, medios sonoros, operaciones persistentes y formas abiertas conservan límites del patrimonio y necesitan prueba específica en el producto que las use.

## Ampliación puntual justificada

Se consultaron únicamente cuatro documentos para detalles que afectaban la construcción: [Pointer Events Level 3](https://www.w3.org/TR/pointerevents3/) para captura/cancelación y acción táctil; [Animation.cancel](https://developer.mozilla.org/en-US/docs/Web/API/Animation/cancel) para rechazo de `finished`; [Animation.commitStyles](https://developer.mozilla.org/en-US/docs/Web/API/Animation/commitStyles) para persistencia inline; [WCAG 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) para separar alternativa de puntero y teclado. No se repitió la investigación general. Los demás fundamentos y referencias provienen de Misión 1 y mantienen su alcance.

## Revisión propia y corrección

Durante construcción se detectó una deficiencia del ejemplo `connect`: reutilizar un `commandId` con otro destino devolvía «already-applied», aunque describía otra intención. Se añadió validación de identidades y comparación del contenido de la orden previa. Un replay de la misma orden sigue siendo idempotente; un identificador reutilizado para otra relación se rechaza. Esto evita que una simplificación didáctica enseñe falsa equivalencia entre identidad técnica e intención.

El ejemplo temporal se acotó a un wrapper de traslación dedicado para no sobreescribir transformaciones ajenas. Declara explícitamente continuidad de posición, no de velocidad. Mantiene el destino final fuera del efecto, captura cancelación esperada y protege limpieza frente a otra animación vigente. No se presenta como un sistema completo de componentes ni sustituye desmontaje, ciclo de vida y control de negocio.

## Ejecución localizada de los ejemplos

Se extrajeron los primeros bloques `js` de ambos recursos y se cargaron sin modificación en una página real de Chromium mediante Playwright. Se ejercitó `connect` con referentes estables, replay, reutilización de identidad, revisión antigua, autorrelación, duplicado y referente ausente. Se ejercitó el retargeter sobre un wrapper visible de 80 × 80: destino 240 px durante 600 ms lineales, retargeting a 40 px antes de llegada, nueva animación a 400 px y sustitución por modalidad reducida a −30 px. Los tiempos son estímulos de prueba, no recomendaciones de diseño.

El primer intento con `/usr/bin/chromium` falló antes de abrir navegador: el wrapper esperaba un binario inexistente en `/usr/lib/chromium/chromium` (salida 127). Se reutilizó después el ejecutable funcional `/tmp/chromium` resuelto por la integración de la misión, con opciones de lanzamiento normales. La existencia de un comando se distinguió de disponibilidad ejecutable.

**Salida original de la ejecución satisfactoria:**

```json
{
  "run_at_utc": "2026-12-03T15:32:05.180782+00:00",
  "browser": "158.0.8127.0",
  "viewport": {"width": 960, "height": 640},
  "interaction": {
    "correct_identity": true,
    "original_unchanged": true,
    "idempotent_replay": true,
    "reused_identity_rejected": true,
    "stale_reference_rejected": true,
    "self_link_rejected": true,
    "duplicate_relation_rejected": true,
    "missing_referent_rejected": true
  },
  "motion": {
    "checks": {
      "sampled_midflight": true,
      "no_position_jump": true,
      "interrupted_reported": true,
      "last_target_settled": true,
      "reduced_semantic_target": true,
      "reduced_cancels_previous": true,
      "no_owned_animation_left": true
    },
    "measured": {
      "before_retarget_px": 33.35,
      "immediately_after_retarget_px": 33.35,
      "last_target_px": 40,
      "reduced_target_px": -30
    }
  },
  "page_errors": [],
  "limits": [
    "Headless Chromium, single version; no physical device.",
    "Numerical continuity and state assertions; no artistic or continuous perceptual judgment.",
    "No assistive-technology execution and no audio listening."
  ]
}
```

Las aserciones comprueban propiedades operativas y numéricas de esos ejemplos en esa versión. No acreditan calidad temporal artística, compatibilidad general, lector de pantalla, escucha ni descubribilidad. La misión requiere además realizaciones integradas y observación del material, registradas por separado.

## Integración y límites pendientes

Los paquetes usan rutas comunes a `shared/orientation.md`, `shared/continuity.md`, `shared/creative-bridge.md`, `shared/heritage-index.md` y adaptadores `native-web.md`, `motion.md`, `observation.md`; se verificó sintaxis YAML y resolución de los recursos propios. `quick_validate.py` de la skill de creación devolvió `Skill is valid!` para ambos paquetes. Es una comprobación estructural, distinta de la ejecución registrada arriba. La integración final debe verificar también esos recursos compartidos y la distribución extraída, incluyendo su acceso profundo. No se instalaron skills personales ni se atribuye descubrimiento nativo del anfitrión a la existencia de metadata.

Interacción conserva semántica y acceso; ingeniería sostiene autoridad del estado, persistencia, conflicto y efectos; movimiento realiza presentación, continuidad y medios; visual conserva composición/material; diagnóstico investiga causas inciertas. Son responsabilidades sobre la misma relación, no transferencias obligatorias ni fronteras entre archivos. Todo paquete puede corregir directamente un defecto que comprende.

La profundidad de medios sonoros es una capacidad de realización y diagnóstico documentada, con técnicas condicionadas; esta autoría no incluye escucha. Las afirmaciones de uso por personas nuevas, tecnologías asistidas, dispositivos físicos y recepción artística necesitan evidencia pertinente. Esos límites no impiden usar los paquetes sobre tareas verificables, pero impiden extender sus comprobaciones técnicas a esas otras afirmaciones.
