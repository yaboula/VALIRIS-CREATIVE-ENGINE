# Empezar con VALIRIS

VALIRIS reúne **Creative Engine**, para concebir posibilidades y relaciones con valor, y **Realization Engine**, para materializarlas y perfeccionarlas con juicio propio. Las doce especializaciones son inteligencias que puede utilizar un único agente. La colección no exige equipos, etapas ni documentos de transferencia.

## Primera entrada de un agente

1. Lee el encargo actual y la [orientación conjunta](ORIENTATION.md). Reconoce el objeto, su estado efectivo, lo que debe conservarse y la libertad que tienes para intervenir.
2. Usa las situaciones del catálogo para reconocer una contribución posible. Lee el `SKILL.md` correspondiente antes de atribuirle una decisión. Abre sus recursos próximos o su patrimonio cuando una pregunta concreta requiera mayor profundidad.
3. Trabaja sobre el objeto y comprueba el resultado con el medio pertinente. Si el trabajo revela otra necesidad, cambia de foco sin convertir ese paso en una ceremonia. Conserva las decisiones y las condiciones que necesitará la continuación.

Son instrucciones de entrada, no tres fases obligatorias de cada encargo. Una corrección pequeña puede utilizar un solo núcleo y terminar en el artefacto corregido. Una concepción extensa puede volver varias veces a los mismos fundamentos.

El usuario puede pedir «concibe y realiza esta aplicación», «materializa esta identidad», «perfecciona este producto» o «corrige esta interacción». No tiene que nombrar skills. El agente debe reconocer y ejercer las especializaciones pertinentes.

## Encontrar el conocimiento

- [Catálogo y orientación conjunta](ORIENTATION.md#descubrir-la-contribución-pertinente): doce entradas con situaciones, responsabilidades y rutas.
- [Patrimonio Creative](collection/shared/knowledge-index.md): 53 unidades, ocho enriquecimientos, capítulos completos y atlas.
- [Patrimonio Realization](realization-engine/mission-02/shared/heritage-index.md): 42 unidades históricas y seis capítulos aplicados.
- [Relaciones interdisciplinares](collection/shared/interdisciplinary.md) y [puente de realización](realization-engine/mission-02/shared/creative-bridge.md): relaciones ya constituidas que se reutilizan.
- [Contexto creativo vivo](collection/shared/context.md) y [continuidad material](realization-engine/mission-02/shared/continuity.md): dos perspectivas sobre el mismo proyecto y soporte.

El catálogo también puede consultarse sin abrir un editor:

```bash
python3 tools/catalog.py
python3 tools/catalog.py --engine realization
python3 tools/catalog.py --skill valiris-conceptos-interfaz
python3 tools/catalog.py --skill valiris-conceptos-interfaz --read
```

Sin `--read`, el comando muestra metadatos y ruta. Con `--read`, devuelve el núcleo completo elegido. Ninguna de las dos operaciones selecciona por el agente ni acredita utilización intelectual.

## Comprobar y empezar a utilizar

```bash
python3 tools/verify.py .
python3 -m http.server 8765 --bind 127.0.0.1
```

Abre `http://127.0.0.1:8765/examples/mesa-de-montaje/` para el ejercicio conjunto, o `http://127.0.0.1:8765/examples/claros-continuidad/` para la realización y perfeccionamiento de una concepción existente. Las [instrucciones](USAGE.md) distinguen ejemplos nuevos, aplicaciones canónicas y sus pruebas.

La lectura de archivos funciona con independencia del proveedor. Hace falta un agente con acceso a estos archivos y con herramientas adecuadas para el encargo. Esta colección no instala capacidades en un anfitrión; consulta la [transición externa](EXTERNAL-INTEGRATION.md).
