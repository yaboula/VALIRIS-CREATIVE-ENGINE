#!/usr/bin/env python3
"""Generate navigable correspondence from the immutable M1 inventory and authored decisions."""
from common import MISSION, ROOT, read_json, write_json

V='skills/valiris-realizacion-visual/'
I='skills/valiris-interaccion-acceso/'
T='skills/valiris-movimiento-medios/'
S='skills/valiris-ingenieria-realizacion/'
D='skills/valiris-diagnostico-perfeccionamiento/'
def ref(prefix,name):return prefix+'references/'+name+'.md'
MAP={
'RE-M01':([V+'SKILL.md',ref(V,'composition-and-type')],'Calibrar cuerpo, medida, interlineado, métricas reales y saltos; usar texto del producto y observar carga y reflujo.'),
'RE-M02':([V+'SKILL.md',ref(I,'access-and-input')],'Separar caja, masa óptica, área operable y posición cuantitativa; corregir dibujo sin falsear valor ni colisionar objetivos.'),
'RE-M03':([V+'SKILL.md',ref(V,'color-image-and-matter')],'Resolver jerarquía y legibilidad sobre capas compuestas; intervenir localmente en fondo, recorte o luminancia conservando materialidad.'),
'RE-M04':([ref(V,'color-image-and-matter')],'Construir familias por relaciones de forma, trazo y papel; mantener la condición documental o ficticia de cada activo.'),
'RE-M05':([V+'SKILL.md',ref(V,'responsive-craft')],'Recomponer por anclajes y relaciones de identidad; permitir otra densidad y protagonismo sin copiar coordenadas.'),
'RE-M06':([I+'SKILL.md',ref(V,'composition-and-type'),ref(I,'access-and-input'),'../knowledge/02-experience-and-accessibility.md'],'Escribir etiquetas y mensajes desde efecto y autoridad reales, manteniendo voz y condición de conocimiento.'),
'RE-M07':([V+'SKILL.md',ref(D,'material-judgment')],'Desarrollar una relación material emergente, comparar su contribución y ejercer sólo la autoridad concedida para adoptarla.'),
'RE-T01':([T+'SKILL.md',ref(T,'temporal-mechanics')],'Separar tiempo operativo y presentación; interpolar desde estado mostrado y atender interrupción sin fingir confirmación.'),
'RE-T02':([T+'SKILL.md',ref(T,'composition-and-media')],'Componer material sonoro, envolvente, espacio, motivos y silencio con reloj y observación sonora pertinentes; no inferir escucha.'),
'RE-T03':([ref(T,'composition-and-media'),ref(V,'color-image-and-matter')],'Variar función, registro y contexto de un motivo manteniendo relaciones reconocibles; evitar repetición mecánica de preset.'),
'RE-T04':([T+'SKILL.md',ref(T,'composition-and-media')],'Componer encuentros, superposición y pausas entre líneas; controlar jerarquía y conflicto, no sólo disparar varias animaciones.'),
'RE-T05':([ref(T,'composition-and-media')],'Definir invariantes y grados de libertad de una forma variable; observar encuentros concretos y distinguirlos de cobertura universal.'),
'RE-T06':([T+'SKILL.md',ref(I,'access-and-input')],'Preservar acceso al recorrido y control bajo reducción de movimiento, pausa y modalidad alternativa; no reducir toda trayectoria al extremo.'),
'RE-O01':([I+'SKILL.md',S+'SKILL.md',ref(S,'state-and-recovery')],'Realizar transiciones desde evento, referente, condición y efecto permitido; distinguir foco, selección, borrador, pendiente y confirmado.'),
'RE-O02':([I+'SKILL.md',S+'SKILL.md',ref(V,'responsive-craft')],'Conservar identidad, contexto y duración de estado al cambiar vista, ancho o modalidad; comprobar retorno, no sólo apariencia.'),
'RE-O03':([ref(I,'operations-and-continuity'),ref(S,'state-and-recovery')],'Agrupar undo por intención, conservar inversas válidas y límites de efectos externos; no recuperar permisos mediante instantáneas.'),
'RE-O04':([ref(I,'operations-and-continuity'),ref(S,'state-and-recovery')],'Distinguir referencia viva, copia y derivación; conservar versión, procedencia y autoridad de actualización al transferir.'),
'RE-O05':([ref(S,'computational-representations'),ref(I,'operations-and-continuity')],'Representar operación, conjunto y decisiones locales con identidad; revalidar anclajes y no autorizar nuevos miembros por pertenencia.'),
'RE-O06':([I+'SKILL.md',S+'SKILL.md',ref(S,'computational-representations')],'Mostrar fijaciones y grados de libertad del control; detectar incompatibilidades y ofrecer acciones que comparten el mismo modelo.'),
'RE-O07':([I+'SKILL.md',ref(I,'operations-and-continuity')],'Derivar oportunidades de hechos y alcance de memoria; distinguir ausencia, desconocido y actividad real sin fabricar continuidad.'),
'RE-O08':([ref(I,'operations-and-continuity'),ref(S,'rendering-and-performance')],'Separar edición, consulta y reproducción cuando lo pida la actividad; comprobar la recomposición del significado al reusar recursos.'),
'RE-C01':([S+'SKILL.md',ref(S,'computational-representations')],'Elegir representación por trabajo que permite realizar y repartir entre persona y medio; conservar unidades y significado espacial.'),
'RE-C02':([S+'SKILL.md',ref(V,'responsive-craft'),ref(I,'access-and-input')],'Cambiar granularidad, detalle o medio sin perder pregunta, referentes y operación; verificar accesibilidad de la comparación.'),
'RE-C03':([ref(S,'computational-representations'),ref(D,'causal-investigation')],'Separar fuente, interpretación y posición propia con versiones y vigencia; un cambio de fuente no reescribe las notas.'),
'RE-C04':([ref(S,'computational-representations')],'Derivar texto, supuestos y consecuencias de una misma revisión; mantener las limitaciones del modelo visibles.'),
'RE-C05':([S+'SKILL.md',ref(S,'computational-representations')],'Conservar dependencias de escenarios y pares conjuntos al muestrear; no combinar marginales como si fueran independientes.'),
'RE-C06':([ref(S,'computational-representations')],'Conservar alcance explicativo y criterio de valor por modelo antes de comparar decisiones; no sumar métricas incompatibles.'),
'RE-C07':([ref(S,'computational-representations')],'Extraer una operación explicitando entradas, fijaciones, referencias y ámbito; un preset no adquiere por sí solo esa semántica.'),
'RE-C08':([S+'SKILL.md',ref(S,'computational-representations')],'Representar expresión residual con huecos y contextos; conservar ramas y no ejecutar efectos externos por completar una parte.'),
'RE-C09':([I+'SKILL.md',ref(S,'computational-representations'),ref(D,'causal-investigation')],'Al editar un resultado elegir explícitamente causa o fijación; mostrar alternativas y rechazar un objetivo incompatible.'),
'RE-A01':([ref(I,'operations-and-continuity'),ref(S,'computational-representations')],'Vincular respuesta a objeto, versión, fragmento y alcance; mantener reparable el referente tras cambios.'),
'RE-A02':([I+'SKILL.md',ref(S,'computational-representations')],'Distinguir aceptación de un paquete de preferencias aisladas; convergencia de réplicas no constituye acuerdo.'),
'RE-A03':([ref(I,'operations-and-continuity'),ref(S,'computational-representations')],'Separar expectativa, condición observable y consecuencia autorizada; no disparar efectos por una mera predicción.'),
'RE-A04':([ref(I,'operations-and-continuity'),ref(S,'computational-representations')],'Mantener perspectivas y funciones de mediación diferenciadas; no convertir contribución en asignación de responsabilidades.'),
'RE-A05':([ref(I,'operations-and-continuity'),ref(S,'computational-representations')],'Conservar obras y prácticas existentes al introducir operaciones nuevas; modelar autoridad y sostén humano sin inventar gobernanza.'),
'RE-E01':([D+'SKILL.md',ref(D,'causal-investigation')],'Elegir instrumento por afirmación, conservar condición y resultado, separar código, render, interacción y recepción.'),
'RE-E02':([D+'SKILL.md',ref(D,'material-judgment')],'Distinguir atribución causal de elección artística; conservar condiciones comparables o declarar cambios de conjunto.'),
'RE-E03':([D+'SKILL.md',ref(D,'material-judgment')],'Identificar virtud material y radio de consecuencias, corregir causa y volver al conjunto afectado.'),
'RE-E04':([D+'SKILL.md',ref(T,'composition-and-media')],'Registrar originales, revisión, medio y condiciones; no convertir fotogramas o notación en experiencia temporal o escucha.'),
'RE-E05':([D+'SKILL.md',ref(D,'causal-investigation')],'Auditar denominador y semántica del detector; conservar errores, exclusiones y diferencia entre PASS acotado y calidad.'),
'RE-E06':([ref(D,'material-judgment'),ref(V,'color-image-and-matter')],'Mantener fuente, transformación y condición del material donde circula; reparar distribución y representación sin borrar historia.'),
'RE-E07':([D+'SKILL.md','shared/continuity.md'],'Cerrar con alcance resuelto, límites concretos, revisión y continuación recuperable; no transformar ausencia de prueba en fallo o éxito.')
}

# These entries need distinct semantic destinations in the compact index.
# Keep the canonical formulations intact and show the applicable writing
# knowledge alongside typography, rather than letting list order hide either.
PROXIMAL_LINKS = {
    'RE-M06': [
        ('Microcopy aplicado', '../knowledge/02-experience-and-accessibility.md#5-escritura-operativa-y-microcopy'),
        ('Escritura operativa', ref(I, 'access-and-input')+'#formularios-y-escritura-operativa'),
        ('Composición y tipografía', ref(V, 'composition-and-type')),
    ],
    'RE-O07': [
        ('Oportunidades, memoria y recomposición', ref(I, 'operations-and-continuity')+'#oportunidades-memoria-y-recomposición'),
    ],
}

def generate():
    source=read_json(ROOT/'realization-engine/evidence/heritage-map.json')
    units=[]
    for unit in source['units']:
        resources,decision=MAP[unit['id']]
        units.append({'id':unit['id'],'title':unit['canonical_title'],'source_path':unit['source_path'],'source_blob_sha':unit['source_blob_sha'],'canonical_commit':unit['canonical_commit'],'constitutive_resources':resources,'material_decision':decision,'historical_limit':unit['material_limits_retained'],'evidence_status':'Constituted in authored resources. This mapping is not an execution or a claim that every mechanism was exercised.'})
    write_json(MISSION/'evidence/heritage-correspondence.json',{'method':'42 canonical identities preserved; concrete authored destinations and decisions. Runtime evidence is reported separately.','units':units})
    lines=['# Patrimonio compartido · accesos por problema','',
      'Los núcleos contienen oficio constitutivo. Estas rutas permiten profundizar en técnicas, condiciones, ejemplos y límites; no son pasos obligatorios. Leer el recurso que cambie una decisión. Un enlace no acredita carga ni contribución.', '',
      '## Seis capítulos aplicados de Misión 1','',
      '| Pregunta | Recurso completo preservado |','|---|---|']
    chapters=[('Composición, tipografía, color, imagen, espacio y adaptación','01-visual-and-material-craft.md'),('Operación, estados, recorrido, lenguaje y modalidades de acceso','02-experience-and-accessibility.md'),('Identidad, datos, render, concurrencia, representación y continuidad','03-frontend-systems.md'),('Capacidad, versión y límites de los once medios tecnológicos','04-technology-adapters.md'),('Gesto, tiempo, motivos, coreografía y medios','05-motion-and-temporal-media.md'),('Evidencia, causa, intervención, conservación de virtudes y cierre','06-observation-and-refinement.md')]
    for question,file in chapters:lines.append(f'| {question} | [{file}](../../knowledge/{file}) |')
    lines+=['','## Unidades históricas y traducción de oficio','','Los 42 identificadores conservan el canon `71834e4b155cb9f1bed11a95738e2a6b25c3ee2c`, presente sin cambios en la base de Misión 1. Abrir la unidad completa para sus ejemplos, contraejemplos y procedencia. La correspondencia no afirma que todas las capacidades hayan sido ejecutadas.', '', '| Unidad y fundamento | Decisión de realización | Recurso próximo |','|---|---|---|']
    for u in units:
        sourcepath='../../../'+u['source_path']+'#'+u['id'].lower()
        destinations=PROXIMAL_LINKS.get(u['id'], [('Oficio aplicado', u['constitutive_resources'][-1])])
        destination_links='; '.join(f'[{label}](../{destination})' for label,destination in destinations)
        lines.append(f'| [{u["id"]} · {u["title"]}]({sourcepath}) | {u["material_decision"]} | {destination_links} |')
    lines+=['','## Encontrar una necesidad avanzada','','Si al arrastrar un resultado cambian varias cosas, recuperar RE-O06/C09. Si una regla general debe conservar excepciones, RE-O05. Si parte del resultado está pendiente pero existe cálculo conocido, RE-C08. Si los rangos individuales no describen situaciones posibles, RE-C05/C06. Si una aceptación pertenece a una combinación que cambió, RE-A01/A02. Si una corrección borra una cualidad valiosa, RE-E03 y RE-M07.', '',
      '## Procedencia y límites heredados','','Los capítulos conducen a los expedientes de origen. Sus fuentes externas, licencias, lecturas parciales y límites de medios conservan su propio alcance. La distribución incluye copias generadas de los recursos locales necesarios; no importa los corpus externos ni declara completos los pendientes históricos. Creative Behavior sigue suspendido y esta colección no modifica Creative ni sus auditorías.', '',
      'La [correspondencia completa](../evidence/heritage-correspondence.json) conserva hashes canónicos, destinos y límites por unidad. Los registros de autoría distinguen lectura completa y lectura focal. Las realizaciones y su evidencia se juzgan por separado.']
    (MISSION/'shared/heritage-index.md').write_text('\n'.join(lines)+'\n')
    return {'units':len(units),'applied_chapters':len(chapters)}

if __name__=='__main__':print(generate())
