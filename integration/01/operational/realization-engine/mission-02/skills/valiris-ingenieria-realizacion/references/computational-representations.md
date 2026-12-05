# Representaciones, reglas y cálculo que siguen siendo operables

## Contenido

- [Elegir una representación por la operación](#elegir-una-representación-por-la-operación)
- [Mantener relaciones y excepciones](#mantener-relaciones-y-excepciones)
- [Conservar una expresión incompleta](#conservar-una-expresión-incompleta)
- [Abrir causas editables](#abrir-causas-editables)
- [Preservar dependencias en incertidumbre](#preservar-dependencias-en-incertidumbre)
- [Mantener el argumento en la misma versión](#mantener-el-argumento-en-la-misma-versión)
- [Hacer explícita la referencia compartida](#hacer-explícita-la-referencia-compartida)

Profundizar aquí cuando la capacidad prometida depende de relaciones, modelos o instrumentos. No imponer estas estructuras a una página cuya composición se resuelve en flujo normal. Fundamento: RE-C01–C09, RE-O04–O08, RE-A01–A05 y capítulo aplicado 03; originales en el [patrimonio](../../../shared/heritage-index.md).

## Elegir una representación por la operación

Precisar qué debe poder localizarse, compararse, transformarse y mantenerse al actuar. Elegir marcas y estructura que exterioricen ese trabajo sin atribuirles significados nuevos. Una matriz permite detectar dependencia compartida; una red permite seguir conexiones; una escala alineada permite comparar magnitudes. Ninguna es superior sin esa pregunta. Distinguir mostrar un valor, hacer accesible su consulta y permitir operar sobre él.

**Realización de una comparación.** Identificar entidades por ID, vincular cada marca a su dato y mantener escala/unidad comunes cuando se compara magnitud. Ofrecer un estado de selección explícito y un punto estable de lectura. Una actualización de layout no debe cambiar la entidad bajo el foco ni reordenar constantemente el referente. Para un dato ausente, representar el hueco; unir los extremos puede inventar continuidad. Para una selección, decidir si resalta el mismo conjunto o filtra y cambia el denominador.

La técnica de dibujo depende del trabajo medido. DOM ofrece semántica y composición textual; SVG permite marcas geométricas individuales y estilos; Canvas puede convenir para dibujo frecuente de muchas marcas; WebGL permite otra distribución del trabajo. El coste real incluye hit testing, escala de píxeles, accesibilidad, texto, memoria y mantenimiento. No convertir 1.000 o 10.000 elementos en un umbral universal.

Al usar Canvas, mantener modelo semántico fuera del bitmap. Convertir coordenadas de puntero al espacio del modelo y resolver la entidad afectada; dibujar no crea selección accesible. Implementar una vía equivalente por teclado y representación textual según la operación: una tabla puede permitir inspeccionar puntos, pero no sustituir automáticamente una trayectoria editable. Conservar foco lógico aunque se redibuje el lienzo. Escalar el backing store por densidad de píxeles cuando sea pertinente y evaluar su coste; multiplicar ancho y alto por DPR multiplica área aproximadamente por DPR².

**Perfeccionamiento de una virtud.** Una comparación estable permite recordar referentes. Antes de optimizarla con virtualización, medir si se conserva el objeto activo y si se puede buscar un elemento no montado. Si el coste está en recalcular escalas para datos invariantes, memoizar esa transformación puede conservar mejor la actividad que retirar material visible.

## Mantener relaciones y excepciones

Una operación persistente necesita al menos una definición, un ámbito de aplicación y decisiones locales con referencia suficiente. Por ejemplo:

```js
const rule = { id: 'gap-after-voice', revision: 3, minutes: 2 };
const application = {
  id: 'gap-17', sourceId: 'voice-9', sourceRevision: 4,
  ruleId: rule.id, ruleRevision: rule.revision,
  local: { kind: 'override', minutes: 3.5, reason: 'Respiración elegida' }
};
```

Una regla nueva puede actualizar aplicaciones que siguen vinculadas; una excepción deliberada se conserva. Si cambió el audio origen, validar si la excepción sigue señalando el mismo acontecimiento. Si no puede reconstruirse esa referencia, marcarla para revisión y mantener el material previo accesible cuando exista. Reaplicar la regla a todo para mantener uniformidad destruye parte de la capacidad.

Separar operaciones que parecen similares: desligar una instancia conserva el valor y retira vínculo futuro; cambiar la definición afecta el ámbito vinculado; cambiar un valor de una instancia puede crear una excepción; eliminar una relación no elimina automáticamente sus miembros. Mantener esas decisiones en datos y lenguaje de la interfaz.

**Restricción y fijación.** En una secuencia, `inicioB = finA + pausa` mantiene relación; `inicioB = 20` fija un momento. Si se alarga A y ambas condiciones no pueden cumplirse, producir una incompatibilidad identificada. No cambiar silenciosamente la pausa, velocidad vocal o hora fija por ser el campo menos visible. El instrumento puede mostrar qué se movería bajo cada alternativa antes de comprometerla.

**Extraer una herramienta de una construcción.** Elegir qué constantes pasan a ser entradas y qué relaciones constituyen la herramienta. Reemplazar referencias de objetos originales por parámetros donde corresponda. Probar con un caso de escala, contenido y geometría diferentes: una abstracción que conserva coordenadas del origen puede producir resultados convincentes y erróneos. Duplicado, plantilla y operación generadora siguen siendo opciones legítimas. La mayor generalidad no es una virtud automática.

## Conservar una expresión incompleta

Usar un resultado residual cuando la actividad permite trabajo útil antes de resolver todas las partes. La estructura debe retener las operaciones pendientes y el contexto de cada uso. Ejemplo reducido:

```js
const proposal = {
  kind: 'sum', terms: [
    { kind: 'minutes', value: 12 },
    { kind: 'hole', id: 'travel', instance: 'room-a-to-b',
      context: { distanceMeters: 80, mode: 'walk' } }
  ]
};
```

Un evaluador puro puede resolver términos disponibles y devolver la misma suma con el hueco contextual. Mostrar «12 min + traslado por decidir» conserva más que «incompleto»; mostrar «12 min total» fabrica una conclusión. El módulo [continuity.mjs](../../../adapters/examples/continuity.mjs) implementa deliberadamente sólo sumas de duraciones no negativas e identidades de hueco/instancia. Es un ejemplo verificable de esa distinción, no un lenguaje general ni un sistema de tipado incremental.

Conservar contexto estático y dinámico cuando importen. Saber que la regla dispone de `distancia` y `modo` no aporta sus valores para una instancia. Completar la regla puede dejar una instancia pendiente si su distancia falta. Una misma regla aplicada a dos trayectos no tiene por qué dar el mismo número. Una excepción fijada puede permanecer ligada sólo a su instancia.

Para expresiones más amplias, definir semántica antes de implementar. Una condición desconocida conserva condición **y ambas ramas**; devolver sólo la condición pierde la operación. Evitar ejecutar efectos en ramas todavía indeterminadas. Una evaluación parcial puede calcular geometría o duración; no debe enviar una invitación, reservar recursos o publicar material hasta que las condiciones del efecto estén resueltas y autorizadas.

**Diagnóstico.** Si un total cambia de parcial a completo sin resolver un hueco, seguir el dato desde input vacío hasta coerción numérica: `Number('')` produce cero y puede borrar desconocimiento. Si una regla completa afecta igual a todos los usos, comprobar que no se reutiliza el primer contexto dinámico. Si un cambio breve bloquea la interfaz, medir dependencias afectadas: tamaño del texto editado no determina coste de propagación.

## Abrir causas editables

Si una persona cambia una consecuencia visible, conservar la procedencia necesaria para identificar causas modificables. En una relación `inicioImagen = finFrase + pausa`, desplazar la imagen puede permitir cambiar pausa o fin de frase. Si la voz está fijada, descartar esa segunda alternativa. Cambiar duración de la imagen no altera necesariamente su inicio. Un candidato debe mostrar qué causa cambia y qué consecuencias posteriores produce.

**Procedimiento material acotado.** Para una relación lineal conocida, calcular candidatos variando una causa a la vez dentro de límites. Recalcular la construcción completa, verificar fijaciones y dominio, y presentar sólo candidatos distintos en su significado. Comparar el resultado y su alcance antes de comprometer. No afirmar que ese método encuentra todas las soluciones de un sistema no lineal.

| Candidato | Resultado inmediato | Continuidad diferente |
|---|---|---|
| Aumentar pausa local | Imagen llega después | Sólo cambia esta aparición; conserva regla general. |
| Cambiar regla de separación | Misma imagen se desplaza | Cambian todas las instancias vinculadas. |
| Prolongar fragmento previo | Puede llegar al mismo instante | Cambia ritmo y posiblemente todas las relaciones siguientes. |

El mismo aspecto final no garantiza el mismo material de trabajo. Mantener el candidato como propuesta hasta la acción de compromiso pertinente; un preview no debe alterar silenciosamente toda la definición. Si nada satisface fijaciones, declarar incompatibilidad y localizar qué condición habría que reconsiderar. No relajarla de forma oculta ni atribuir al sistema conocimiento de la intención.

Una imagen final sin información de construcción no permite recuperar su proceso verdadero. Puede inspirar una reconstrucción plausible, con ese estatuto. En un valor directamente conocido, un control convencional puede resolver mejor el ajuste; no forzar edición inversa por sofisticación.

## Preservar dependencias en incertidumbre

Cuando la pregunta depende de situaciones conjuntas, conservar cada muestra como un escenario completo. Si las parejas son `(A=1,B=2)` y `(A=3,B=4)`, B supera A en ambos casos. Si son `(1,4)` y `(3,2)`, lo hace en uno. Las distribuciones marginales son iguales; barajarlas por separado cambia la respuesta. Esta diferencia de RE-C05 es comprobable sin atribuir validez empírica a un modelo.

Guardar procedencia del escenario, unidades, supuesto y peso sólo si existe fundamento para ese peso. Una colección de diez perspectivas cualitativas no implica probabilidad 0,1. Para comparar cambios, conservar semilla/muestras cuando ese control permita atribuir la diferencia a la intervención; informar límites de muestreo. No hacer depender una acción irreversible de una muestra inestable sin una política justificada.

La pregunta puede pedir exactitud de proporción, reconocimiento de rareza, inspección de configuraciones o elección bajo valores. Esas tareas no se acreditan con la misma representación. Una animación de escenarios puede ayudar a ver relaciones y dificultar comparar cantidades. Añadir resumen, pausa o consulta exacta según la operación, sin hacer de esas alternativas un duplicado superficial.

Para varios modelos, comparar unidades, horizonte y tipo de consecuencia. No contar modelos casi idénticos como evidencia independiente. Mostrar dónde cambia una opción al cambiar supuestos y qué observación sería discriminante. Mantener calidad del modelo separada de precisión de cálculo e incertidumbre dentro de él. Una recomendación numéricamente óptima bajo supuestos no acredita valor artístico ni consentimiento de quienes asumirían consecuencias. RE-C05/C06.

## Mantener el argumento en la misma versión

Un instrumento explicativo necesita que afirmaciones, supuestos, cálculo y texto correspondan a una revisión común. Derivar conclusión textual desde el mismo resultado utilizado para las cifras. Si un trayecto ya no cabe en 45 minutos al cambiar el tiempo por obra, retirar o condicionar la afirmación «cabe en 45 minutos». No dejar la conclusión fija mientras cambia la gráfica.

Mantener la explicación inicial comprensible sin interacción obligatoria. Los controles abren preguntas dentro del modelo; si sólo permiten rangos que confirman una tesis, no ofrecen una discusión abierta. Distinguir cambiar un parámetro de cuestionar una relación del modelo. Si alguien rechaza «tiempo fijo por obra», un slider de rapidez no responde a la objeción.

Conservar versiones de datos al comparar. Una actualización silenciosa de la fuente puede atribuir a la acción de la persona una diferencia causada por datos nuevos. Congelar la base durante la comparación o señalar y reconstruir deliberadamente el cambio. Un snapshot estable no vuelve adecuado un modelo; conserva una condición de interpretación.

Para evidencia e interpretación, usar identidades distintas si pueden divergir: documento, afirmación, apoyo declarado y posición de una persona. Retirar una fuente puede invalidar una dependencia calculada; no revoca automáticamente una decisión humana sin conocer su relación. Un evento «abrió documento» no autoriza `comprendido: true`. RE-C03/C04.

## Hacer explícita la referencia compartida

Conservar a qué material respondió una persona: ID, revisión, fragmento y condiciones pertinentes. Un tiempo absoluto puede dejar de señalar el mismo acontecimiento después de un corte; localizar por identidad de segmento y conservar original cuando sea necesario. Mostrar que una referencia necesita reparación si no se puede traducir con confianza. No mover un comentario a otra versión como si hubiera respondido a ella.

Para un paquete de compromisos, guardar su estructura y alcance, no sólo preferencias independientes. Si cambia un término del que dependía una aceptación, evaluar si sigue dentro de autorización previa. No renovar todas las respuestas por cada corrección ni trasladarlas automáticamente a cualquier recombinación. La política pertenece a la actividad y debe ser visible en su realización. RE-A01/A02.

Un compromiso contingente separa expectativa, condición observable y consecuencia asumida. El dato que activa la condición necesita fuente, fecha y significado acordados. Un cambio de umbral puede cambiar el compromiso aunque todos los campos sean válidos. Una réplica técnicamente convergente no produce acuerdo; un permiso de software no representa autoridad institucional. RE-A03.

Al traducir entre representaciones compartidas, mantener diferencias significativas. «Disponible» puede significar acceso para una persona y ausencia de mantenimiento para otra. Sincronizar IDs permite relacionarlas; no autoriza asignar trabajo. Cuando una nueva práctica cambia lo que se puede hacer con obras anteriores, migrar formato no basta: conservar invitación, alcance y participación elegidos. RE-A04/A05.

La prueba pertinente combina modelo y superficie: modificar el origen, volver a la respuesta, examinar vigencia y realizar la continuación autorizada. Pruebas sobre JSON pueden demostrar preservación de referencias; no demuestran comprensión conjunta ni adopción de una práctica. Conservar ese límite sin renunciar a construir la parte material verificable.
