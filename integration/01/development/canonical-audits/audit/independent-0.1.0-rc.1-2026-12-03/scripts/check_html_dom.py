from pathlib import Path
import json
from lxml import html
R=Path('/workspace/scratch/55235b97f453/audit-valiris-rc1');Q=R/'technical/deliverable-review'
doc=html.fromstring((R/'deliverables/VALIRIS_registro_auditoria.html').read_text())
sections={}
for section in doc.xpath('//main/section'):
 sections[section.get('id')]=[{'dataset':{k[5:].replace('-','_'):v for k,v in a.attrib.items() if k.startswith('data-')},'hidden':False} for a in section.xpath('.//article[contains(@class,"record")]')]
fixture={'tabs':[b.get('data-tab') for b in doc.xpath('//nav/button')],'sections':sections,'script':doc.xpath('//script/text()')[0],'external_scripts':doc.xpath('//script/@src'),'external_images':[s for s in doc.xpath('//img/@src') if not s.startswith('data:')],'embedded_images':len(doc.xpath('//img'))}
(Q/'html-dom-fixture.json').write_text(json.dumps(fixture,ensure_ascii=False))
print({'sections':{k:len(v) for k,v in sections.items()},'external_scripts':fixture['external_scripts'],'external_images':fixture['external_images']})
