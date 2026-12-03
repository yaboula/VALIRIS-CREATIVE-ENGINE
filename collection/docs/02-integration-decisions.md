# Decisiones de construcción e integración

Estado: registro de decisiones del constructor bajo el mandato E2E; no aceptación definitiva ni auditoría independiente. La [aprobación arquitectónica](../../architecture/12-owner-architecture-approval.md) y el [mandato](00-owner-mandate.md) tienen precedencia sobre propuestas históricas. Las decisiones siguientes implementan esos fundamentos; no se presentan como nuevas decisiones estratégicas del propietario.

## D01 — Una fuente editorial y una distribución de colección completa

Se edita la colección en collection/ y se conservan intactos los 417 archivos de la base aprobada. Los siete paquetes fuente contienen instrucciones, constitución cercana, preguntas y metadata de interfaz. El corpus profundo permanece en sus rutas canónicas. La modalidad principal requiere el repositorio completo: las carpetas individuales no son paquetes autocontenidos independientes.

La exposición nativa usa .agents/skills con enlaces a los paquetes canónicos. Una exportación genera archivos físicos de esas mismas fuentes, recursos compartidos y patrimonio, con manifiesto de hashes y sin depender de symlinks. Se evita mantener siete copias editoriales del corpus. La redundancia técnica de la exportación es trazable y regenerable, no una nueva fuente de conocimiento.

El usuario pidió construir y publicar una candidata en GitHub y entregar archivos preparados para uso/instalación. La prescripción de skill-creator sobre instalación personal no sustituye ese destino explícito: se usan sus convenciones de formato, inicialización, metadata y verificación, sin instalar permanentemente la candidata en el catálogo personal de ChatGPT. La autoría está versionada en el repositorio autorizado.

## D02 — Orientación visible sin octava autoridad

La fuente es [orientation.md](../shared/orientation.md). El adaptador genera AGENTS.md en la raíz y rebasa sus enlaces; cada skill enlaza además la fuente común para lectura explícita. Así hay una vía anterior a la selección y otra al abrir directamente un paquete. AGENTS.md no decide qué dimensión debe liderar ni impone una secuencia. El agente activo conserva continuidad.

La presencia del archivo no se confunde con exposición probada: el expediente técnico distinguirá comprobación de contenido, catálogo nativo y ejecución efectiva. La carga inicial puede depender de la superficie y de instrucciones de ámbito más cercano. El núcleo permanece legible manualmente si el host no descubre skills.

## D03 — Constitución dentro de la entrada, profundidad próxima y corpus íntegro

Cada SKILL.md contiene mecanismos y distinciones capaces de cambiar la concepción antes de una búsqueda. Las constituciones próximas desarrollan ejemplos, condiciones y relaciones; las preguntas permiten reconocimiento y recuperación. Los capítulos originales y expedientes conservan la profundidad C/D. No se convierte cada unidad en una instrucción ni se exige leer todos los recursos para cualquier encargo.

Se descartaron tanto siete envoltorios breves que sólo remiten a P08 como siete bibliotecas completas inyectadas de una vez. La decisión acepta un coste de contexto mayor que un contrato mínimo a cambio de conocimiento constitutivo real. Los ensayos deben comprobar si ese coste resulta proporcionado y si las aportaciones aparecen en el resultado; la extensión no acredita excelencia.

## D04 — Colaboración sobre una posibilidad, con responsabilidades diferenciadas

Las especializaciones conservan su objeto de juicio y pueden originar ideas. Una representación puede inventar una capacidad; una relación interactiva cambiar el producto; una visión sensible transformar los encuentros. Los recorridos comunes incorporan ocho relaciones de P08 con nuevos casos hipotéticos y contracasos. Son accesos a posibilidades, no un router ni algoritmo creativo.

Se conserva la distinción entre disponibilidad, lectura/carga, ejercicio intelectual, delegación y decisión adoptada. No se programó orquestación, concurrencia ni invocación mutua. La delegación utilizada para construir y revisar esta candidata no es una dependencia del producto. La modalidad prioritaria sigue siendo un agente.

## D05 — Contexto por significado, no siete entregables

El soporte de [contexto vivo](../shared/context.md) conserva visión o posibilidad, relaciones, decisiones con autoridad, fundamento y madurez, alternativas, materiales y continuación. Su estructura es opcional y ajustable. No archiva cada razonamiento ni simula memoria autónoma. Los ejercicios de reanudación deberán partir de un contexto explícito y observar qué se conserva realmente.

Una alternativa puede cambiar varias dimensiones juntas sin borrar la concepción vigente. La autorización amplia del encargo ya concede decisiones intermedias; no se vuelve a pedir cada vez. La adopción que exceda esa libertad conserva la autoridad correspondiente. El futuro motor de realización recibe relaciones, cualidades, libertades y condiciones de comprobación, no sólo pantallas aprobadas.

## D06 — La suficiencia no es una cuota

Una intervención parcial puede terminar sin ejercer todas las especializaciones. Una concepción global debe sostener lo que promete. Se eligen escenas o contrastes por las relaciones decisivas del encargo, sin número universal de alternativas, componentes, activaciones o pruebas. Los casos convencionales y las renuncias forman parte de la colección: un comando puntual, una obra fija o no construir una aplicación pueden ser mejores decisiones.

## D07 — Procedencia y alcance material conservados

Las fuentes investigadas aportan conocimiento mediante análisis y síntesis de VALIRIS. No se han instalado skills externas ni copiado sus instrucciones como nuevos paquetes. Los materiales artísticos se conservan mediante el atlas y sus accesos, con el estatuto de observación de cada caso. No se incorporan nuevas imágenes, partituras, películas o PDF de terceros ni se les atribuye licencia abierta. [Procedencia y reutilización](03-provenance-and-reuse.md).

## D08 — Verificación por clases de afirmación

Se separan estructura, identidad documental, acceso, descubrimiento técnico, ejercicios de concepción, ejecución del agente, observación cualitativa y evidencia experimental. Las herramientas de validación son auxiliares de distribución y auditoría; no forman el método creativo de uso. La correspondencia permite localizar incorporación y límites, sin convertir un recuento en calidad.

Los subagentes de construcción y de ejercicio pertenecen a esta revisión interna. No se les atribuye independencia estadística ni se sustituye la auditoría posterior. El objetivo es descubrir y reparar deficiencias, preservar salidas brutas y permitir refutación.

## D09 — Frontera estratégica y antecedentes inalterados

Realization conserva sus 42 unidades y no se construye. Creative Behavior y la skill monolítica permanecen suspendidos. H05 no se declara resuelta y el archivo del último dictamen independiente no se inventa. Los imperativos y estados antiguos se interpretan con las decisiones posteriores sin editar retrospectivamente su texto.

## D10 — Persistencia verificable

Se publica por checkpoints sustantivos y se compara la base completa. La lectura pública de Git está disponible; el primer intento de escritura por Git no dispuso de autenticación de envío. Se utilizó después la conexión GitHub autorizada, creando árboles sobre la base y actualizando main con la versión esperada. No se hizo force push. Cada publicación debe verificar árbol y contenido antes de llamarse persistida. Esta alternativa de transporte no altera la arquitectura ni crea un bloqueo de misión.
