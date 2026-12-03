# Partitura de luz con velocidad abierta

Propongo una **partitura que conserve la construcción de cada recorrido**: su distancia, la regla de duración, la evolución del brillo y su reparto entre tres destinos virtuales, L1, L2 y L3. Puedes componer esa construcción antes de decidir cuánto tarda. Las unidades de distancia son las declaradas para la composición; no presuponen medidas de una habitación ni sensores.

## Una regla, dos contextos

Tomaría inicialmente una velocidad **constante y compartida**, todavía sin elegir. La regla es `duración(d) = d / v`, con `v` expresada en unidades por segundo y admisible sólo si es positiva y finita.

| Uso de la regla | Contexto propio | Resultado conservado | Ensayo explícito con v = 2 |
|---|---|---|---|
| Recorrido A | Distancia = 3 | `3 / v` segundos | 1,5 segundos |
| Recorrido B | Distancia = 8 | `8 / v` segundos | 4 segundos |

Hay **una decisión pendiente y dos aplicaciones distintas**. El inspector de la regla muestra qué entrada espera; el de cada aplicación muestra los valores concretos que recibió. No basta una etiqueta común de «incompleto»: deben conservarse la división, la referencia a la velocidad pendiente y la distancia de cada uso. Así, completar `v` permite recomponer ambos resultados desde sus respectivos contextos. Es la distinción entre conservar cálculo pendiente y guardar simplemente una casilla vacía.[1]

Compartir la expresión tampoco equivale a copiar una duración ya calculada: si cambias la distancia de B, sólo cambia su resultado; si cambias la velocidad compartida, cambian ambos. Una excepción como «B dura cuatro segundos» debe declararse como duración independiente, con su vínculo suspendido, y poder volver a la regla.[2]

La velocidad vacía permanece abierta. Cero sería una entrada incompatible, no otra forma de ausencia. Ninguno de esos estados borra las curvas ya compuestas.

## Qué puedes seguir editando y viendo

Quedan editables distancias, orden, destinatarios, curvas y regla. La distancia declarada gobierna el cálculo; mover los símbolos de las lámparas en el escenario sólo organiza la vista. Cada cambio muestra su alcance: «este recorrido» o «regla compartida».

La curva de brillo usa **avance relativo**, `u`, desde 0 hasta 1. Su altura es el brillo de composición, entre 0 % y 100 %. Con velocidad constante, `u = t / duración`: un pico colocado en el 25 % permanece en ese punto proporcional aunque después cambie la velocidad. Los segundos se deducen; no se inventan.

Sin velocidad puedes:

- Inspeccionar curvas, picos, mesetas, mínimos y distribución entre destinos, recorriéndolos manualmente.
- Comparar duraciones relativas: B dura `8/3` veces A. Si colocas A seguido de B, el total pendiente es `11/v`.
- Reproducir un boceto a ritmo de demostración, claramente rotulado, o ensayar una velocidad en una variante temporal. Cerrar el ensayo devuelve la decisión a su estado abierto; «adoptar velocidad» la incorpora.

No aparece un total numérico en segundos mientras falta `v`. Las curvas pueden ocupar el mismo ancho para facilitar su edición, pero la vista conjunta conserva la proporción temporal 3:8. Así no confunde igualdad de espacio de trabajo con igualdad de duración.

## De un recorrido a tres destinos

Como primera composición, propongo A de L1 a L2 y B de L2 a L3, consecutivos. Durante A, una transferencia sencilla reparte su brillo `B_A(u)` así: L1 recibe `B_A(u) × (1−u)`, L2 recibe `B_A(u) × u` y L3 permanece en cero. Durante B ocurre el mismo reparto entre L2 y L3.

Esto separa dos decisiones: **cuánto brillo hay** y **dónde se reparte**. Puedes modificar la envolvente sin redibujar el destino, o cambiar la transferencia conservando la envolvente. La pantalla muestra tres canales numéricos y sus representaciones luminosas. Es una composición de señales; no afirma que exista luz continua entre lámparas ni que la luminosidad física reproduzca exactamente la pantalla. En los límites, se hace visible cualquier salto entre el final de A y el inicio de B para que puedas componerlo deliberadamente.

## Dibujar y componer por teclado

El gesto dibuja de izquierda a derecha sobre el plano avance–brillo. La posición horizontal, no la rapidez de la mano, determina dónde sucede cada cambio. El trazo se conserva como puntos y segmentos editables; no queda convertido en una imagen. Suavizar o simplificar sería una transformación opcional, previsualizable y reversible.

El teclado opera sobre **esa misma construcción**, mediante una lista ordenada de puntos coordinada con la curva. Permite insertar, eliminar y desplazar puntos intermedios, introducir avance y brillo exactos, y elegir el comportamiento entre puntos: lineal, sostenido o curvo. En un tramo curvo, sus controles de forma también tienen valores editables por teclado. La forma admitida se mantiene dentro del intervalo de brillo.

Por ejemplo, puedes crear esta evolución sin dibujar:

`(0 %, 0 %) → (20 %, 90 %) → (35 %, 25 %) → (60 %, 70 %) → (80 %, 70 %) → (100 %, 0 %)`.

Hay dos ascensos, una caída intermedia y una meseta. Compartir inicio y final con otra curva no hace equivalentes esas composiciones.[3]

La interacción propuesta conserva estas diferencias:

- **Recorrer:** Tab cambia de región; las flechas recorren puntos sin modificarlos. El foco indica recorrido, posición, brillo y tramo siguiente.
- **Componer:** entrar en edición permite ajustar avance o brillo con pasos elegibles y valores escritos. Insertar añade un punto donde decidas; eliminar recompone el tramo y muestra el resultado. No hay que acertar un intervalo durante una reproducción.
- **Examinar:** un cursor independiente permite avanzar, pausar o comparar versiones. Se mantiene el mismo punto de referencia al volver a editar. Una descripción como «asciende hasta el 20 %, cae hasta el 35 %, vuelve a subir y sostiene» ayuda a inspeccionar la tendencia sin recitar todas las muestras.
- **Recuperar:** deshacer revierte una intención —un trazo o una edición— y devuelve el foco a su referente. Siempre existe una salida de la región de edición mediante teclado.

Cambiar de modalidad no duplica la curva ni sustituye sus detalles. El dibujo favorece la continuidad del gesto; el teclado ofrece construcción deliberada y precisión. La equivalencia buscada es poder autorar toda la evolución, no reproducir la misma experiencia corporal.

## Cuándo estaría preparada para un envío futuro

Una versión podría prepararse cuando las duraciones tengan valores válidos, el orden esté resuelto y los tres destinos estén asignados explícitamente. Elegir la velocidad sólo actualiza la composición y su previsualización; no desencadena un envío. Un envío futuro tendría su propia acción sobre una versión identificada, separada del cálculo y de la reproducción virtual.

Esta entrega es una concepción. No he conectado ni controlado lámparas. La fidelidad luminosa y la capacidad efectiva de componer con teclado requieren un prototipo y observación situada; la descripción no las acredita. Una comprobación especialmente reveladora sería construir los dos pulsos y la meseta con ambos medios, cambiar después la velocidad y verificar qué decisiones permanecen.

### Fundamento consultado

[1] [S030, cálculo pendiente y contextos por instancia](../../../research/piece-08/analyses/S030-live-programming-holes.md). [2] [C006, herencia de expresiones y alcance](../../../research/piece-08/complementary/C006-computational-possibilities.md). [3] [CE-F11, continuidad de la actividad entre modalidades](../../../research/piece-08/consolidated/creative/accion-continuidad.md#ce-f11). Las soluciones concretas anteriores son propuestas para este encargo.
