from pathlib import Path
import json,re,html,base64,hashlib,collections,datetime
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak, LongTable, Table, TableStyle, Image, KeepTogether
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT,TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
R=Path('/workspace/scratch/55235b97f453/audit-valiris-rc1');D=R/'deliverables';REPO=R.parent/'valiris-source'
A=json.loads((D/'VALIRIS_auditoria_integral.json').read_text());C=A['candidate']['commit']
for name,file in [('Sans','OpenSans-Regular.ttf'),('Sans-Bold','OpenSans-Bold.ttf'),('Sans-Italic','OpenSans-Italic.ttf'),('Sans-BoldItalic','OpenSans-BoldItalic.ttf')]:pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/open-sans/'+file))
pdfmetrics.registerFontFamily('Sans',normal='Sans',bold='Sans-Bold',italic='Sans-Italic',boldItalic='Sans-BoldItalic')
pdfmetrics.registerFont(TTFont('Mono','/usr/share/fonts/truetype/noto/NotoMono-Regular.ttf'))
NAVY=colors.HexColor('#172b3b');TEAL=colors.HexColor('#116b68');INK=colors.HexColor('#25333e');GRAY=colors.HexColor('#63727d');PALE=colors.HexColor('#edf4f3');LINE=colors.HexColor('#d5dfdf');CREAM=colors.HexColor('#f6f3eb')
styles={
 'body':ParagraphStyle('body',fontName='Sans',fontSize=9.6,leading=14,spaceAfter=7.2,textColor=INK,splitLongWords=True,allowWidows=0,allowOrphans=0),
 'small':ParagraphStyle('small',fontName='Sans',fontSize=8,leading=11.2,spaceAfter=5,textColor=GRAY,splitLongWords=True),
 'cell':ParagraphStyle('cell',fontName='Sans',fontSize=8.3,leading=11.6,spaceAfter=0,textColor=INK,splitLongWords=True),
 'cellhead':ParagraphStyle('cellhead',fontName='Sans-Bold',fontSize=8.3,leading=11.6,textColor=colors.white),
 'h1':ParagraphStyle('h1',fontName='Sans-Bold',fontSize=23,leading=29,spaceBefore=0,spaceAfter=17,textColor=NAVY,keepWithNext=True),
 'h2':ParagraphStyle('h2',fontName='Sans-Bold',fontSize=14,leading=19,spaceBefore=13,spaceAfter=8,textColor=TEAL,keepWithNext=True),
 'h3':ParagraphStyle('h3',fontName='Sans-Bold',fontSize=11,leading=15,spaceBefore=10,spaceAfter=6,textColor=NAVY,keepWithNext=True),
 'h4':ParagraphStyle('h4',fontName='Sans-Bold',fontSize=9.8,leading=14,spaceBefore=8,spaceAfter=5,textColor=INK,keepWithNext=True),
 'bullet':ParagraphStyle('bullet',fontName='Sans',fontSize=9.4,leading=13.7,leftIndent=12,firstLineIndent=-9,spaceAfter=5,textColor=INK),
}
W,H=A4;M=48;CW=W-2*M

def inline(s,pdf=False):
 stash=[]
 def keep(t):stash.append(t);return f'ZZZPLACEHOLDER{len(stash)-1}ZZZ'
 def link(m):
  label=m.group(1);url=m.group(2)
  if not re.match(r'https?://',url):return html.escape(label)
  if pdf:return keep(f'<link href="{html.escape(url,quote=True)}" color="#116b68">{html.escape(label)}</link>')
  return keep(f'<a href="{html.escape(url,quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(label)}</a>')
 s=re.sub(r'\[([^\]]+)\]\(([^\s)]+)\)',link,s)
 s=re.sub(r'`([^`]+)`',lambda m:keep(('<font name="Mono" size="8.5">' if pdf else '<code>')+html.escape(m.group(1))+('</font>' if pdf else '</code>')),s)
 s=html.escape(s)
 s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>' if pdf else r'<strong>\1</strong>',s)
 s=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>' if pdf else r'<em>\1</em>',s)
 for i,v in enumerate(stash):s=s.replace(f'ZZZPLACEHOLDER{i}ZZZ',v)
 return s

def para(s,kind='body'):return Paragraph(inline(str(s),True),styles[kind])
def heading(s,level=1,toc=True):
 p=para(s,'h'+str(min(level,4)));p._heading_level=level;p._toc=toc
 return p

def table(rows,widths=None,header=True):
 if not rows:return Spacer(1,1)
 cells=[[para(v,'cellhead' if i==0 and header else 'cell') for v in row] for i,row in enumerate(rows)]
 n=len(rows[0]);widths=widths or ([CW/n]*n)
 t=LongTable(cells,colWidths=widths,repeatRows=1 if header else 0,hAlign='LEFT',splitByRow=1)
 ts=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,0),.5,LINE),('LINEBELOW',(0,1),(-1,-1),.3,LINE)]
 if header:ts+=[('BACKGROUND',(0,0),(-1,0),NAVY),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f5f8f8')])]
 t.setStyle(TableStyle(ts));t.spaceAfter=9;return t

def md_blocks(text,shift=0,toc=False):
 lines=text.strip().splitlines();i=0;out=[]
 while i<len(lines):
  line=lines[i].strip()
  if not line:i+=1;continue
  h=re.match(r'^(#{1,6})\s+(.+)$',line)
  if h:
   out.append(heading(h.group(2),min(4,len(h.group(1))+shift),toc));i+=1;continue
  if line=='---':out.append(Spacer(1,5));i+=1;continue
  if line.startswith('|') and i+1<len(lines) and re.match(r'^\|?[\s:|-]+\|',lines[i+1].strip()):
   rows=[]
   while i<len(lines) and lines[i].strip().startswith('|'):
    l=lines[i].strip()
    if not re.match(r'^\|[\s:|-]+\|$',l):rows.append([x.strip() for x in l.strip('|').split('|')])
    i+=1
   widths=([CW*.20,CW*.80] if len(rows[0])==2 else None)
   out.append(table(rows,widths));continue
  if re.match(r'^[-*]\s+',line):out.append(para('• '+line[2:],'bullet'));i+=1;continue
  if re.match(r'^\d+\.\s+',line):out.append(para(line,'bullet'));i+=1;continue
  block=[line];i+=1
  while i<len(lines) and lines[i].strip() and not re.match(r'^(#{1,6}\s|\||[-*]\s|\d+\.\s|---$)',lines[i].strip()):block.append(lines[i].strip());i+=1
  out.append(para(' '.join(block)))
 return out

def md_html(text,shift=0):
 lines=text.strip().splitlines();out=[];i=0
 while i<len(lines):
  line=lines[i].strip()
  if not line:i+=1;continue
  h=re.match(r'^(#{1,6})\s+(.+)$',line)
  if h:
   level=min(6,len(h.group(1))+shift);out.append(f'<h{level}>{inline(h.group(2))}</h{level}>');i+=1;continue
  if line=='---':out.append('<hr>');i+=1;continue
  if line.startswith('|') and i+1<len(lines) and re.match(r'^\|?[\s:|-]+\|',lines[i+1].strip()):
   rows=[]
   while i<len(lines) and lines[i].strip().startswith('|'):
    l=lines[i].strip()
    if not re.match(r'^\|[\s:|-]+\|$',l):rows.append([x.strip() for x in l.strip('|').split('|')])
    i+=1
   out.append('<div class="table-scroll"><table><thead><tr>'+''.join('<th>'+inline(v)+'</th>' for v in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+inline(v)+'</td>' for v in row)+'</tr>' for row in rows[1:])+'</tbody></table></div>');continue
  if re.match(r'^[-*]\s+',line):
   vals=[]
   while i<len(lines) and re.match(r'^[-*]\s+',lines[i].strip()):vals.append(lines[i].strip()[2:]);i+=1
   out.append('<ul>'+''.join('<li>'+inline(v)+'</li>' for v in vals)+'</ul>');continue
  block=[line];i+=1
  while i<len(lines) and lines[i].strip() and not re.match(r'^(#{1,6}\s|\||[-*]\s|---$)',lines[i].strip()):block.append(lines[i].strip());i+=1
  out.append('<p>'+inline(' '.join(block))+'</p>')
 return '\n'.join(out)

def url_of(x):
 if x.get('url') and ('#' in x['url'] or not (x.get('lines') or x.get('anchor'))):return x['url']
 if not x.get('path') or str(x['path']).startswith('/'):return ''
 u=f"https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/{x.get('commit',C)}/{x['path']}"
 if x.get('lines'):u+=f"#L{x['lines'][0]}-L{x['lines'][-1]}"
 elif x.get('anchor'):u+='#'+x['anchor']
 return u

def loc_label(x):
 p=x.get('path','')
 match=re.search(r'collection/skills/([^/]+)/(.+)',p)
 if match:
  lookup={v['path'].split('/')[-1]:v['id'] for v in json.loads((REPO/'collection/manifest.json').read_text())['specializations']}
  label=lookup.get(match[1],match[1])+' · '+{'SKILL.md':'núcleo','references/constitution.md':'constitución','references/questions.md':'preguntas'}.get(match[2],match[2])
 else:label=p.split('/')[-1] or 'Fuente'
 if x.get('lines'):label+=f" · L{x['lines'][0]}–{x['lines'][-1]}"
 elif x.get('anchor'):label+=' · §'+x['anchor']
 return label

def loc_md(xs,limit=None):
 xs=xs[:limit] if limit else xs;seen=set();parts=[]
 for x in xs:
  u=url_of(x);lab=loc_label(x)
  if (u,lab) in seen:continue
  seen.add((u,lab));parts.append(f'[{lab}]({u})' if u else lab)
 return '; '.join(parts)

def knowledge_order(x):
 k=x['id'];p=0 if k.startswith('CE-F') else 1 if k.startswith('CE-A') else 2 if k.startswith('CE-J') else 3 if k.startswith('EN') else 4
 n=int(re.search(r'\d+',k).group()) if re.search(r'\d+',k) else 0
 return p,n
K=sorted(A['knowledge']['items'],key=knowledge_order);CON=A['contracts']['items']

class AuditDoc(BaseDocTemplate):
 def __init__(self,path):
  super().__init__(str(path),pagesize=A4,leftMargin=M,rightMargin=M,topMargin=49,bottomMargin=48,title='VALIRIS — Auditoría crítica independiente 0.1.0-rc.1',author='Auditoría independiente · ChatGPT',subject='Suficiencia intelectual, conocimiento, Modelo 4, distribución y evidencia',pageCompression=1)
  self.addPageTemplates(PageTemplate(id='main',frames=[Frame(M,48,CW,H-97,id='normal',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=self.draw_page))
  self._bookmark_counter=0
 def beforeDocument(self):
  self._bookmark_counter=0
 def draw_page(self,c,doc):
  c.saveState()
  if doc.page>1:
   c.setStrokeColor(LINE);c.setLineWidth(.5);c.line(M,H-32,W-M,H-32)
   c.setFont('Sans-Bold',7);c.setFillColor(GRAY);c.drawString(M,H-24,'VALIRIS · AUDITORÍA INDEPENDIENTE')
   c.setFont('Sans',7);c.drawRightString(W-M,H-24,'0.1.0-rc.1 · 3 DIC 2026')
   c.line(M,34,W-M,34);c.setFont('Sans',7);c.drawString(M,23,'Objeto fijo 051a017… · Alcance y límites explícitos')
   c.drawRightString(W-M,23,str(doc.page))
  c.restoreState()
 def afterFlowable(self,f):
  if isinstance(f,Paragraph) and hasattr(f,'_heading_level'):
   self._bookmark_counter+=1;key='h'+str(self._bookmark_counter);text=f.getPlainText();self.canv.bookmarkPage(key)
   level=f._heading_level
   if f._toc and level<=2:
    tl=level-1;self.notify('TOCEntry',(tl,text,self.page,key));self.canv.addOutlineEntry(text,key,tl,False)

story=[]
# Cover
story.append(Spacer(1,20));story.append(Paragraph('AUDITORÍA CRÍTICA INDEPENDIENTE',ParagraphStyle('kicker',fontName='Sans-Bold',fontSize=10,leading=14,textColor=TEAL,spaceAfter=24)))
story.append(Paragraph('VALIRIS',ParagraphStyle('brand',fontName='Sans-Bold',fontSize=49,leading=57,textColor=NAVY,spaceAfter=3)))
story.append(Paragraph('Creative Engine',ParagraphStyle('brand2',fontName='Sans',fontSize=29,leading=37,textColor=NAVY,spaceAfter=18)))
story.append(para('Colección 0.1.0-rc.1 · Informe integral','h2'));story.append(Spacer(1,28))
verdict=Table([[Paragraph('FAVORABLE CON RESERVAS<br/>NO BLOQUEANTES',ParagraphStyle('v',fontName='Sans-Bold',fontSize=16,leading=23,textColor=TEAL))]],colWidths=[CW]);verdict.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PALE),('BOX',(0,0),(-1,-1),.6,LINE),('LEFTPADDING',(0,0),(-1,-1),17),('TOPPADDING',(0,0),(-1,-1),17),('BOTTOMPADDING',(0,0),(-1,-1),17)]));story.append(verdict);story.append(Spacer(1,22))
story.append(para('Suficiencia intelectual, conservación del conocimiento y preparación para uso mediante lectura explícita de archivos. Funcionamiento nativo y eficacia creativa comparativa permanecen sin acreditar.'))
story.append(Spacer(1,25));story.append(para('3 de diciembre de 2026 · Europe/Madrid','small'))
story.append(para('Candidata: `051a01726708b41572b0d70864e7a079ac48a73c`','small'))
story.append(para('Fuentes originales conservadas. Sin cambios en GitHub, Lucid, skills o contratos. La aceptación definitiva corresponde al propietario.','small'));story.append(Spacer(1,20))
story.append(para('Incluye siete dictámenes individuales, 62 elementos de conocimiento y sus 264 destinos, 54 correspondencias contractuales, ocho ejercicios originales, cinco ejecuciones nuevas y comprobaciones técnicas independientes.','small'))
story.append(PageBreak());story.append(heading('Guía de lectura',1,False));story.append(para('El dictamen y sus razones aparecen primero. Los anexos conservan la profundidad de cada especialización y el juicio por elemento, destino y cláusula. Los enlaces de fuente fijan revisión y localizador; el registro HTML permite búsqueda y el JSON conserva la estructura y los registros originales.'))
toc=TableOfContents();toc.levelStyles=[ParagraphStyle('toc0',fontName='Sans-Bold',fontSize=10,leading=14,spaceBefore=8,textColor=NAVY),ParagraphStyle('toc1',fontName='Sans',fontSize=8.6,leading=12,leftIndent=13,spaceBefore=3,textColor=INK)];story.append(toc)
def part(title):story.append(PageBreak());story.append(heading(title,1,True))
part('I · Dictamen y evaluación del conjunto')
main=re.sub(r'^# .+\n','',A['narrative'],count=1);story+=md_blocks(main,toc=True)
part('II · Dictámenes de las siete especializaciones')
story.append(para('Las revisiones siguientes se elaboraron por responsabilidades y se integraron mediante contraste de destinos. «Núcleo» significa SKILL.md; «constitución» y «preguntas» son los dos recursos próximos de cada paquete. Las citas de colección corresponden a la candidata fija; ORIG remite al patrimonio 71834e4…. El registro por elemento restituye las rutas completas.'))
special_md=[]
t=A['specialization_reports']['p01-p02'];t='## P01:'+t.split('## P01:',1)[1].split('## Adaptación contractual:',1)[0];special_md.append(t)
t=A['specialization_reports']['p03-p04'];t='## Dictamen individual P03:'+t.split('## Dictamen individual P03:',1)[1].split('## Constitución compartida',1)[0];special_md.append(t)
t=A['specialization_reports']['p05-p06-p07'];prefix=t.split('## P05 ·',1)[0];legend=prefix[prefix.index('| Clave |'):].split('\n\n',1)[0];story+=md_blocks(legend);t='## P05 ·'+t.split('## P05 ·',1)[1].split('## Contratos, correcciones',1)[0];special_md.append(t)
for t in special_md:story+=md_blocks(t,toc=True)
part('III · Evaluación de los ocho ejercicios originales');story+=md_blocks(re.sub(r'^# .+\n','',A['old_exercise_report'],count=1),toc=True)
part('IV · Ensayos nuevos y contracasos');newmd=(R/'experiments/independent-assessment.md').read_text();story+=md_blocks(re.sub(r'^# .+\n','',newmd,count=1),toc=True)
story.append(heading('Muestra observada · N03',2,True));img=R/'experiments/N03-treatment/study-observed.png';story.append(Image(str(img),width=CW,height=CW*.7));story.append(Spacer(1,8));story.append(para('QUÉ GRAN COSA. Estudio vectorial estático producido en N03 y observado por el auditor. Se juzga composición visible; no movimiento, sonido ni recepción. SVG final 1000 × 700, con tipografía convertida en trazados.','small'))
story.append(heading('Evaluación ciega de N01',2,True));blind=(R/'experiments/N01-blind-review/assessment.md').read_text();story+=md_blocks(re.sub(r'^# .+\n','',blind,count=1),shift=1,toc=False)
part('V · Hallazgos, límites y prioridades')
story.append(para('Cinco hallazgos de riesgo o enriquecimiento y tres límites de alcance se mantienen diferenciados. Ningún riesgo se presenta como un defecto de comportamiento demostrado. La limitación nativa impide certificar ese modo de funcionamiento; no se atribuye al código o a la constitución de las skills sin evidencia.'))
for f in A['findings']:
 story.append(heading(f['id']+' · '+f['title'],2,True))
 for lab,k in [('Naturaleza y gravedad','nature'),('Evidencia','evidence'),('Razón','reasoning'),('Consecuencia','consequence'),('Estado observado','observational_status'),('Orientación','resolution_orientation')]:
  v=f[k]+(' · '+f['severity'] if k=='nature' else '');story.append(para('**'+lab+'.** '+v))
 story.append(para('**Alcance:** '+', '.join(f['scope'])+'. **Bloqueante:** no dentro del alcance evaluado. **Registros de origen:** '+', '.join(f['analyst_aliases'])+'.','small'))
 story.append(para('**Localizadores:** '+loc_md(f['locations']),'small'))
for f in A['limitations']:
 story.append(heading(f['id']+' · '+f['title'],2,True));story.append(para(f['consequence']));story.append(para('**Siguiente comprobación pertinente:** '+f['next_step']));story.append(para('Evidencia: '+', '.join('`'+p+'`' for p in f['evidence']),'small'))
part('VI · Registro razonado de los 62 elementos')
story.append(para('Cada ficha conserva el juicio sobre la unidad fuente, los matices y la evaluación de sus destinos. Las aportaciones declaradas por el constructor permanecen separadas en el JSON. «Lectura del destino» no significa ejecución; la fuente puede haber sido leída por un analista y el destino por otro, con esa atribución expresa. Los niveles son descripciones de proximidad, no puntuaciones.'))
for k in K:
 story.append(heading(k['id']+' · '+k['title'],3,False));story.append(para('**Juicio.** '+str(k['judgment'])));story.append(para('**Matices y límites.** '+str(k['nuances_limits'])));story.append(para('**Fuente:** '+loc_md([k['source']]),'small'))
 rows=[['Destino y profundidad','Transformación examinada y evidencia']]
 for d in k['destinations']:
  refs=loc_md(d.get('locators',[]) or d.get('declared_locators',[]),2)
  note=d.get('judgment','')
  rows.append([d['specialization']+' · '+d.get('level',''),str(note)+(('\n\n'+refs) if refs else '')])
 story.append(table(rows,[CW*.23,CW*.77]))
part('VII · Las 54 correspondencias contractuales')
story.append(para('Se compararon los contratos completos, además de las 54 filas y 66 citas exactas del mapa. La adaptación conserva profundidad y autoridad y retira precedencias temporales universales. Una fila correcta no demuestra por sí sola conservación perfecta; las reservas adicionales de P01/P05 se mantienen en el registro de hallazgos.'))
for sp in ['P01','P02','P03','P04','P05','P06','P07']:
 story.append(heading(sp,2,True));rows=[['Cláusula','Juicio y localizadores']]
 for x in CON:
  if x['specialization']!=sp:continue
  refs='Original: '+loc_md(x['original_locators'],1)+'. Candidata: '+loc_md(x['candidate_locators'],2)
  rows.append([x['id'],x['judgment']+'\n\n'+refs])
 story.append(table(rows,[CW*.25,CW*.75]))
part('VIII · Cobertura efectiva y comprobaciones')
cov=A['coverage'];story.append(para('La cobertura distingue lectura semántica, inspección parcial, observación visual y verificación de identidad. Los registros por combinación de ruta y revisión pueden incluir el mismo archivo en dos commits; no deben sumarse como contenidos diferentes. Tampoco se suman los 417 archivos de identidad al número de lecturas.'))
story.append(table([['Clase','Alcance registrado'],['Documentos de paquete completos','21 · siete núcleos, siete constituciones, siete accesos por preguntas'],['Diseños completos','7'],['Conocimiento y destinos','62 elementos · 264 destinos declarados, con juicio y fundamento'],['Contratos','7 responsabilidades · 54 filas · 66 citas exactas'],['Ejercicios','8 originales revisados · 5 ejecuciones nuevas · 1 evaluación comparativa ciega'],['Identidad histórica','417 archivos contrastados con árbol Git'],['Lecturas por ruta y revisión',str(cov['counts_by_file_revision'])]] ,[CW*.33,CW*.67]))
story.append(heading('Comprobaciones técnicas independientes',2,True))
rows=[['Comprobación','Resultado y alcance']]
tech_text={
'T01-historical-independent':'417 archivos coinciden con el árbol Git histórico; el manifiesto contiene todos los archivos de la base.',
'T02-final-versus-distributed':'47 archivos operativos idénticos entre f9a540… y candidata; cambian sólo cuatro rutas de evidencia.',
'T03-correspondence-regeneration':'La correspondencia regenerada coincide exactamente con la conservada.',
'T04-portable-f9-a':'Primera exportación original: 576 archivos de carga, 577 contando el manifiesto; 33.108.232 bytes; identidad canónica sin incidencias.',
'T04-portable-f9-b':'Segunda exportación original: mismo inventario y mismas identidades; ninguna dependencia de la primera ubicación.',
'T04-portable-final':'Exportación candidata: 578 archivos de carga, 579 con manifiesto; 33.255.194 bytes. Dos archivos de evidencia añadidos explican la diferencia.',
'T05-reproducible-f9':'Ambos manifiestos generados y el publicado son idénticos byte a byte; SHA-256 completo conservado en el apartado técnico y JSON.',
'T06-source-clean':'El repositorio fuente conserva estado limpio; no se modificaron sus archivos.'}
for x in A['technical']['independent-checks.json']['checks']:
 rows.append([x['id'],tech_text[x['id']]])
rows += [['Formato y referencias','27 Markdown y 814 enlaces locales por superficie, comprobados en repositorio y dos distribuciones; sin errores bajo el analizador descrito.'],['Guardas de escritura','Destinos fuente, interior, antecesor, no vacío y AGENTS ajeno rechazados sin pérdida del testigo.'],['Nativo','Fallo antes de inicialización y turno: SQLite14 y sistema de archivos30. Ningún catálogo o turno completado.'],['Nuevos ensayos','Hashes de lectura declarados coincidentes, límites de palabras cumplidos, SVG sin activos externos ni scripts.']]
story.append(table(rows,[CW*.28,CW*.72]))
story.append(heading('Registro de lecturas',2,True));rows=[['Fuente y revisión','Cobertura y lectores']]
for e in cov['entries']:
 p=e['path'];rev=e['commit']; label=p if not p.startswith('/') else Path(p).name
 if not p.startswith('/') and len(rev)==40:label=f'[{label}](https://github.com/yaboula/VALIRIS-CREATIVE-ENGINE/blob/{rev}/{p})'
 ranges=[]
 for er in e['records']:
  rr=er.get('ranges') or []
  if rr and e['effective_mode']!='lectura completa':ranges+= [str(v[0])+'–'+str(v[-1]) for v in rr if isinstance(v,(list,tuple)) and v]
 detail=e['effective_mode']+' · '+', '.join(e['readers'])
 if ranges:detail+=' · rangos '+', '.join(sorted(set(ranges)))
 rows.append([label+' · '+rev[:8],detail])
story.append(table(rows,[CW*.62,CW*.38]))
story.append(heading('Aspectos no verificados',2,True))
for x in cov['not_verified']:story.append(para('• '+x,'bullet'))
story.append(heading('Documentación primaria técnica',2,True))
for x in A['primary_technical_documentation']:story.append(para('['+x['title']+']('+x['url']+') · consultada '+x['retrieved']+'. '+x['scope'],'small'))
part('IX · Encargos y respuestas originales de los ensayos nuevos')
story.append(para('Se reproducen las consignas sustantivas y respuestas sin reescribirlas después de la evaluación. Los envoltorios íntegros, inventarios, claves de anonimización, contexto recibido, SVG y hashes se conservan en el expediente y en el JSON. La repetición de N01 corresponde a tratamiento y control; no a dos versiones corregidas de una misma respuesta.'))
for c in A['new_experiments']['cases']:
 story.append(heading(c['id']+' · '+c['title'],2,True))
 wrapper=c['execution_wrapper'];prompt=wrapper.split('ENCARGO LITERAL\n',1)[-1].strip()
 story.append(para('**Encargo original.** '+prompt));story.append(para('**Respuesta conservada:**','small'));story+=md_blocks(c['response'],shift=2,toc=False)
 if c.get('received_context'):
  story.append(para('**Contexto efectivamente recibido en N04:**','small'));story.append(para(c['received_context'],'small'))
 story.append(para('**Recursos seleccionados:** '+c['resources_selected']+'. **Modo:** '+c['mode']+'.','small'))
# A compact final technical identifier for provenance.
story.append(Spacer(1,16));story.append(para('Fin del informe. Los archivos de evidencia conservan autoría de cada registro, revisión, rangos y hashes. No se realizó una aceptación unilateral ni una modificación de la candidata.','small'))
doc=AuditDoc(D/'VALIRIS_auditoria_integral.pdf');doc.multiBuild(story)

# Self-contained searchable HTML, no network dependencies.
sections={};sections['dictamen']=md_html(main)
sections['especializaciones']=''.join(md_html(t) for t in special_md)
sections['hallazgos']=''
def article(cat,key,title,body,sp='',search=''):
 hay=(key+' '+title+' '+search+' '+re.sub('<[^>]+>',' ',body))
 return f'<article class="record" data-category="{cat}" data-key="{html.escape(key)}" data-sp="{html.escape(sp)}" data-search="{html.escape(hay.casefold(),quote=True)}"><div class="record-id">{html.escape(key)}</div><h2>{html.escape(title)}</h2>{body}</article>'
for f in A['findings']:
 body='<div class="chips"><span>'+html.escape(f['nature'])+'</span><span>Gravedad '+html.escape(f['severity'])+'</span><span>No bloqueante</span></div>'
 for lab,k in [('Evidencia','evidence'),('Razón','reasoning'),('Consecuencia','consequence'),('Estado observado','observational_status'),('Orientación','resolution_orientation')]:body+='<p><strong>'+lab+'.</strong> '+html.escape(f[k])+'</p>'
 body+='<p class="sources">'+inline(loc_md(f['locations']))+'</p>'
 sections['hallazgos']+=article('hallazgos',f['id'],f['title'],body,' '.join(f['scope']), ' '.join(f['analyst_aliases']))
for f in A['limitations']:
 body='<div class="chips"><span>Límite de alcance</span></div><p>'+html.escape(f['consequence'])+'</p><p><strong>Siguiente paso.</strong> '+html.escape(f['next_step'])+'</p><p class="sources">'+html.escape(', '.join(f['evidence']))+'</p>'
 sections['hallazgos']+=article('hallazgos',f['id'],f['title'],body)
sections['conocimiento']=''
for k in K:
 body='<p><strong>Juicio.</strong> '+html.escape(str(k['judgment']))+'</p><p><strong>Matices.</strong> '+html.escape(str(k['nuances_limits']))+'</p><p class="sources">Fuente: '+inline(loc_md([k['source']]))+'</p>'
 for d in k['destinations']:
  refs=loc_md(d.get('locators',[]) or d.get('declared_locators',[]))
  foundation=d.get('foundation','')
  if isinstance(foundation,dict):foundation=' '.join(str(v) for key,v in foundation.items() if key.endswith('basis'))
  body+='<details><summary>'+html.escape(d['specialization']+' · '+d.get('level',''))+'</summary><p>'+html.escape(str(d.get('judgment','')))+'</p><p class="small">'+html.escape(str(foundation))+'</p><p class="sources">'+inline(refs)+'</p><div class="declared"><strong>Declaración del constructor, separada del juicio:</strong> '+html.escape(d['declared_mapping'].get('contribution',''))+'</div></details>'
 sections['conocimiento']+=article('conocimiento',k['id'],k['title'],body,' '.join(d['specialization'] for d in k['destinations']))
sections['contratos']=''
for x in CON:
 body='<p>'+html.escape(x['judgment'])+'</p><p class="small">'+html.escape(x['nuances_limits'])+'</p><p class="sources">Original: '+inline(loc_md(x['original_locators']))+'</p><p class="sources">Candidata: '+inline(loc_md(x['candidate_locators']))+'</p>'
 sections['contratos']+=article('contratos',x['id'],x['specialization']+' · adaptación contractual',body,x['specialization'])
sections['pruebas']='<div class="intro">'+md_html(newmd)+'</div><figure><img alt="Composición estática QUÉ GRAN COSA, producida y observada en N03" src="data:image/png;base64,'+base64.b64encode(img.read_bytes()).decode()+'"><figcaption>N03 · Muestra estática observada. No acredita recepción humana.</figcaption></figure>'
for c in A['new_experiments']['cases']:
 body='<p>'+html.escape(c['judgment'])+'</p><p class="small">'+html.escape(c['limits'])+'</p><details><summary>Encargo original</summary>'+md_html(c['execution_wrapper'].split('ENCARGO LITERAL\n',1)[-1])+'</details><details><summary>Respuesta original íntegra</summary>'+md_html(c['response'],2)+'</details><details><summary>Inventario declarado de lectura</summary><pre>'+html.escape(json.dumps(c['resource_inventory'],ensure_ascii=False,indent=2))+'</pre></details>'
 sections['pruebas']+=article('pruebas',c['id'],c['title'],body,c['resources_selected'])
sections['pruebas']+='<details class="big"><summary>Evaluación ciega íntegra de N01</summary>'+md_html(blind,1)+'</details><details class="big"><summary>Evaluación íntegra de los ocho ejercicios originales</summary>'+md_html(A['old_exercise_report'],1)+'</details>'
for c in A['old_exercises']['cases']:
 body='<p>'+html.escape(c['observable_contribution'])+'</p><p><strong>Límites.</strong> '+html.escape(c['limitations_and_omissions'])+'</p><p class="small">'+html.escape(c['version_status'])+'</p><p class="sources">'+inline(loc_md([{'path':v,'commit':C} for v in c['paths'].values()]))+'</p>'
 sections['pruebas']+=article('pruebas',c['id'],c['judgment'],body,'',' '.join(c.get('knowledge_congruence',[])))
sections['cobertura']='<div class="intro"><h2>Cobertura efectiva</h2><p>'+html.escape(cov['method'])+'</p><div class="stats"><span><b>21</b> documentos de paquete</span><span><b>62</b> elementos</span><span><b>264</b> destinos</span><span><b>417</b> identidades históricas</span></div><h3>No verificado</h3><ul>'+''.join('<li>'+html.escape(s)+'</li>' for s in cov['not_verified'])+'</ul></div>'
for e in cov['entries']:
 body='<p>'+html.escape(e['effective_mode'])+' · '+html.escape(', '.join(e['readers']))+'</p><p class="sources">'+inline(loc_md([{'path':e['path'],'commit':e['commit']}]))+'</p><details><summary>Rangos, lectores y evidencia original</summary><pre>'+html.escape(json.dumps(e,ensure_ascii=False,indent=2))+'</pre></details>'
 sections['cobertura']+=article('cobertura',e['commit'][:8],e['path'],body,'',e['effective_mode'])
nav=[('dictamen','Dictamen'),('especializaciones','7 especializaciones'),('hallazgos','Hallazgos y límites'),('conocimiento','62 elementos'),('contratos','54 cláusulas'),('pruebas','Ejercicios'),('cobertura','Cobertura')]
css='''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#f4f3ee;color:#263540;font:16px/1.65 system-ui,-apple-system,Segoe UI,sans-serif}a{color:#116b68;text-underline-offset:3px}header{background:#172b3b;color:#fff;padding:52px max(24px,calc((100vw - 1180px)/2)) 38px}.kicker{color:#9ed1c8;font-size:12px;font-weight:750;letter-spacing:.16em;text-transform:uppercase}h1{font-size:clamp(34px,5vw,58px);line-height:1.08;letter-spacing:-.04em;margin:16px 0 8px}header p{max-width:900px;color:#d9e3e7;margin:12px 0}header .verdict{display:inline-block;background:#d9efe8;color:#164e4a;padding:9px 16px;border-radius:4px;font-weight:750;margin:15px 0 5px}header code{color:#d5e8e4;font-size:13px;overflow-wrap:anywhere}main{max-width:1180px;margin:0 auto;padding:24px}.toolbar{background:#fff;border:1px solid #d5dfdf;border-radius:8px;padding:18px;margin:0 0 24px;position:sticky;top:0;z-index:5;box-shadow:0 4px 16px #172b3b08}nav{display:flex;gap:7px;flex-wrap:wrap;margin-bottom:14px}button{font:inherit;cursor:pointer;background:#eff4f4;color:#24434c;border:1px solid transparent;padding:8px 12px;border-radius:5px;font-size:14px}button[aria-selected=true]{background:#116b68;color:white}button:hover{border-color:#116b68}.filters{display:flex;gap:10px;flex-wrap:wrap}input,select{font:inherit;padding:10px 12px;border:1px solid #b9c9cd;border-radius:5px;background:#fff;color:#23343f}input{flex:1;min-width:220px}select{max-width:220px}#count{font-size:13px;color:#63727d;margin-top:8px}section{display:none}section.active{display:block}.prose,.record,.intro,.big,figure{background:#fff;border:1px solid #d9e2e2;border-radius:8px;padding:28px 32px;margin:0 0 18px}.prose>h2{font-size:25px;border-top:1px solid #d9e2e2;padding-top:22px;margin-top:34px}.prose>h2:first-child{border-top:0;margin-top:0;padding-top:0}h2{font-size:23px;line-height:1.3;letter-spacing:-.02em;color:#173b47;margin:8px 0 18px}h3{font-size:19px;color:#176561;margin:26px 0 12px}h4{font-size:17px}p{margin:0 0 14px}li{margin:6px 0}.record-id{font-size:12px;color:#64737e;letter-spacing:.08em;font-weight:750}.chips{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 18px}.chips span{font-size:12px;background:#edf4f3;color:#295957;padding:4px 8px;border-radius:3px}details{border-top:1px solid #e1e7e7;margin-top:14px;padding-top:12px}summary{cursor:pointer;color:#16605e;font-weight:650}details[open] summary{margin-bottom:12px}.sources,.small,figcaption{font-size:13px;color:#667781;overflow-wrap:anywhere}.sources a{margin-right:5px}.declared{font-size:13px;background:#f6f4ee;padding:12px;margin:12px 0;color:#586169}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f2f5f5;padding:14px;font-size:12px;line-height:1.5;border-radius:5px}code{font-size:.87em;background:#eef3f3;padding:1px 4px;overflow-wrap:anywhere}header code{background:transparent;padding:0}.table-scroll{overflow:auto;margin:18px 0}table{border-collapse:collapse;width:100%;font-size:14px}th{text-align:left;background:#172b3b;color:#fff;font-weight:650}td,th{padding:12px;border-bottom:1px solid #dbe3e3;vertical-align:top}tbody tr:nth-child(even){background:#f6f8f8}figure{padding:20px}figure img{display:block;width:100%;height:auto}figcaption{padding:12px 4px 0}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:20px 0}.stats span{background:#edf4f3;padding:14px;font-size:12px}.stats b{font-size:26px;display:block;color:#126560}footer{max-width:1180px;margin:0 auto;padding:20px 24px 44px;color:#64737e;font-size:13px}#empty{display:none;padding:30px;text-align:center;color:#63727d}article[hidden]{display:none!important}.record:target{outline:2px solid #116b68} @media(max-width:700px){header{padding:32px 22px}.toolbar{position:static}main{padding:16px}.record,.prose,.intro,.big{padding:22px 18px}.stats{grid-template-columns:repeat(2,1fr)}h2{font-size:21px}} @media print{header{background:#fff;color:#172b3b;padding:20px}header p,header code{color:#334}.toolbar{display:none}section{display:block!important}.record[hidden]{display:block!important}.record,.prose{break-inside:avoid}body{background:#fff}details{display:block}details>*{display:block}footer{page-break-before:avoid}}'''
js='''const tabs=[...document.querySelectorAll('nav button')], q=document.querySelector('#q'), sp=document.querySelector('#sp'), count=document.querySelector('#count');let active='dictamen';function norm(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase()}function apply(){const query=norm(q.value.trim()),spec=active==='cobertura'?'':sp.value,section=document.querySelector('#'+active);let records=[...section.querySelectorAll('.record')],visible=0;records.forEach(e=>{let ok=(!query||norm(e.dataset.search).includes(query))&&(!spec||e.dataset.sp.includes(spec));e.hidden=!ok;if(ok)visible++});count.textContent=records.length?visible+' de '+records.length+' registros visibles':'Texto completo · usa la búsqueda del navegador para recorrer el informe';document.querySelector('#empty').style.display=records.length&&visible===0?'block':'none';q.disabled=!records.length;sp.disabled=!records.length||active==='cobertura';section.querySelectorAll('.intro,figure,.big').forEach(e=>e.hidden=!!query||!!spec)}function activate(id){active=id;tabs.forEach(b=>b.setAttribute('aria-selected',b.dataset.tab===id));document.querySelectorAll('main>section').forEach(s=>s.classList.toggle('active',s.id===id));apply();history.replaceState(null,'','#'+id)}tabs.forEach(b=>b.addEventListener('click',()=>activate(b.dataset.tab)));q.addEventListener('input',apply);sp.addEventListener('change',apply);document.querySelector('#clear').addEventListener('click',()=>{q.value='';sp.value='';apply()});let start=location.hash.slice(1);activate(tabs.some(b=>b.dataset.tab===start)?start:'dictamen');'''
htmlout='<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>VALIRIS · Auditoría crítica independiente</title><style>'+css+'</style></head><body><header><div class="kicker">Auditoría crítica independiente · 3 diciembre 2026</div><h1>VALIRIS<br>Creative Engine</h1><p>Registro integral de dictámenes, hallazgos, correspondencias y evidencia · Colección 0.1.0-rc.1</p><div class="verdict">Favorable con reservas no bloqueantes</div><p>Alcance: suficiencia intelectual, integridad y uso por archivos. Funcionamiento nativo y eficacia comparativa sin certificar. La aceptación definitiva corresponde al propietario.</p><code>'+C+'</code></header><main><div class="toolbar"><nav role="tablist" aria-label="Secciones">'+''.join('<button role="tab" data-tab="'+i+'" aria-selected="false">'+t+'</button>' for i,t in nav)+'</nav><div class="filters"><input id="q" type="search" placeholder="Buscar en la sección seleccionada…" aria-label="Buscar en la sección seleccionada"><select id="sp" aria-label="Filtrar por especialización"><option value="">Todas las especializaciones</option>'+''.join('<option>'+sp+'</option>' for sp in ['P01','P02','P03','P04','P05','P06','P07'])+'</select><button id="clear">Limpiar</button></div><div id="count" role="status" aria-live="polite"></div></div>'
for i,t in nav:
 cls='prose' if i in ['dictamen','especializaciones'] else ''
 htmlout+='<section id="'+i+'" aria-label="'+t+'">'+('<div class="'+cls+'">' if cls else '')+sections[i]+('</div>' if cls else '')+'</section>'
htmlout+='<div id="empty">No hay registros con esos filtros.</div></main><footer>Fuentes fijadas por commit. Las lecturas, identidades, ejecuciones y observaciones se distinguen expresamente. Este archivo es autónomo; los enlaces de fuentes abren GitHub o documentación primaria. No se modificó la candidata.</footer><script>'+js+'</script></body></html>'
(D/'VALIRIS_registro_auditoria.html').write_text(htmlout)
print(json.dumps({'pdf':str(D/'VALIRIS_auditoria_integral.pdf'),'html':str(D/'VALIRIS_registro_auditoria.html'),'pdf_bytes':(D/'VALIRIS_auditoria_integral.pdf').stat().st_size,'html_bytes':(D/'VALIRIS_registro_auditoria.html').stat().st_size},ensure_ascii=False))
