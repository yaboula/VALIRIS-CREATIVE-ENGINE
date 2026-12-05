# Utilizar la colección

## Preparar el espacio

Extrae la distribución completa en una carpeta independiente. Conserva su estructura: una carpeta de skill aislada pierde recursos compartidos y patrimonio. Entrega al agente la ruta de [START.md](START.md), el encargo y los materiales del proyecto. No necesitas elegir manualmente sus especializaciones.

Una instrucción suficiente es: «Lee la entrada de VALIRIS en esta carpeta. Trabaja sobre este proyecto y utiliza las especializaciones que puedan aportar; respeta estas decisiones y entrega una realización comprobada». Añade las restricciones reales del encargo, no una lista obligatoria de skills.

## Cinco formas de entrada

| Encargo | Cómo empieza el agente | Cómo conserva suficiencia |
|---|---|---|
| Concepción y realización conjunta | Comprende la necesidad, concibe las relaciones decisivas y materializa aquellas cuyo juicio requiera un resultado. | Mantiene una intención y un artefacto compartidos; puede volver entre motores. |
| Trabajo predominantemente creativo | Investiga una posibilidad o concepción con los núcleos Creative pertinentes. | Puede producir estudios materiales sin prometer una aplicación terminada. |
| Realización de una concepción existente | Lee la concepción y distingue propiedades confirmadas, referencias, bocetos y libertad de oficio. | Resuelve detalles con Realization; no requiere que Creative produzca otra vez la concepción. |
| Perfeccionamiento de un producto | Observa el producto, sus virtudes, dificultades y condiciones de uso; elige evidencia discriminante. | Interviene sobre causas, conserva identidad y comprueba consecuencias. |
| Intervención localizada | Define la relación pequeña que debe cambiar y lee el núcleo necesario. | Termina con el ajuste suficiente; no moviliza ambos motores por defecto. |

Un ejemplo: «La comparación se pierde a 390 px» puede requerir realización visual e interacción para mantener referentes. Sólo exige reconsideración Creative si la solución cambia la comparación que da valor al producto. No se deduce la selección de la palabra «comparación» por sí sola.

## Conservar un proyecto

Usa su documento, incidencia, conversación o archivo de contexto existente. Guarda lo que cambiaría la continuación: intención y decisiones vigentes, autoridad para modificarlas, objeto/revisión, estado material y evidencia, alternativas abiertas y próximo trabajo. Los recursos [Creative](collection/shared/context.md) y [Realization](realization-engine/mission-02/shared/continuity.md) profundizan en las diferencias entre interpretación, operación, compromiso y persistencia.

Al pasar de concebir a implementar, no reescribas todo: añade estado y restricciones de realización a la misma comprensión. Al volver desde un hallazgo material, conserva qué lo reveló y qué decisión podría cambiar. No confundas una mejora dentro del alcance concedido con una autorización nueva que deba solicitarse.

## Ejecutar las realizaciones

Desde la raíz de la distribución:

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

| Realización | Ruta en el navegador local | Procedencia |
|---|---|---|
| Mesa de montaje | `http://127.0.0.1:8765/examples/mesa-de-montaje/` | Ejercicio nuevo de concepción/realización y retroalimentación. |
| Claros · continuidad | `http://127.0.0.1:8765/examples/claros-continuidad/` | Copia de trabajo para realizar y perfeccionar una concepción existente. |
| Claros canónico | `http://127.0.0.1:8765/realization-engine/mission-02/cases/claros/` | Fuente RC2 preservada. |
| PULSO canónico | `http://127.0.0.1:8765/realization-engine/mission-02/cases/pulso/` | Fuente RC2 preservada. |

Son realizaciones locales con datos ficticios. El almacenamiento del navegador depende del origen, incluido el puerto; cambiarlo no traslada datos. Las funciones de copia/exportación que cada aplicación ofrezca conservan su alcance propio. No hay servidor multiusuario ni sincronización remota implícita.

Los README de los ejemplos documentan su concepción, ejecución, pruebas, límites y comandos exactos. Sus evidencias nuevas están separadas de las fuentes históricas. El expediente de desarrollo contiene versiones previas, instrumentos y resultados brutos completos.

## Verificar integridad y recuperar recursos

```bash
python3 tools/verify.py .
python3 tools/catalog.py --skill valiris-ingenieria-realizacion
python3 tools/catalog.py --skill valiris-ingenieria-realizacion --read
```

El verificador integrado comprueba el inventario, hashes, rutas y doce núcleos. Los verificadores originales Creative y Realization siguen conservados como instrumentos de sus respectivos paquetes; algunos esperan una exposición de siete o cinco entradas y no deben aplicarse sin más a esta raíz integrada.

El patrimonio normal se lee directamente, sin red ni reconstrucción. Algunos originales históricos se almacenan en partes con un índice de integridad. Se conserva el recuperador original Realization:

```bash
python3 realization-engine/mission-02/scripts/materialize_archive.py --help
```

Sigue los argumentos que muestra y el índice concreto del recurso. La reconstrucción comprueba partes y resultado, confina las rutas y rechaza sobrescribir archivos existentes. Escribe el resultado dentro del árbol según el índice: ejecútala en una copia de trabajo de la distribución para conservar intacta la copia destinada a verificación. No es necesaria para leer los doce núcleos ni para abrir las aplicaciones. Los archivos materializados son salidas de usuario posteriores al inventario del paquete limpio.

Las dependencias Node y el navegador sólo son necesarios para reproducir los instrumentos de navegador, no para consultar VALIRIS ni ejecutar las aplicaciones estáticas. Reutiliza un navegador disponible y autorizado; no atribuyas a la presencia de `package.json` una ejecución realizada. Cada informe conserva las versiones observadas.
