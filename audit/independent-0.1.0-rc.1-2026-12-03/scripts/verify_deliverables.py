from pathlib import Path
import json,fitz,hashlib,collections,re
from PIL import Image,ImageOps,ImageDraw
R=Path('/workspace/scratch/55235b97f453/audit-valiris-rc1');D=R/'deliverables';Q=R/'technical/deliverable-review';Q.mkdir(exist_ok=True)
pdf=fitz.open(D/'VALIRIS_auditoria_integral.pdf');sizes=[];issues=[];text=[];renders=[]
for i,p in enumerate(pdf):
 words=p.get_text('words');t=p.get_text();text.append(t);sizes.append(len(t))
 if len(t)<100 and i!=0:issues.append({'page':i+1,'issue':'very little text','characters':len(t)})
 for w in words:
  if w[0]<-1 or w[1]<-1 or w[2]>p.rect.width+1 or w[3]>p.rect.height+1:issues.append({'page':i+1,'issue':'text outside page','word':w[4]})
 pix=p.get_pixmap(matrix=fitz.Matrix(.7,.7),alpha=False);dst=Q/f'page-{i+1:03}.png';pix.save(dst);renders.append(dst)
(Q/'full-report-text.txt').write_text('\n\n'.join(text))
for start in range(0,len(renders),16):
 cellw,cellh=320,470;sheet=Image.new('RGB',(cellw*4,cellh*4),'#dce4e5');draw=ImageDraw.Draw(sheet)
 for j,src in enumerate(renders[start:start+16]):
  im=Image.open(src);im.thumbnail((cellw-14,cellh-30));x=(j%4)*cellw+(cellw-im.width)//2;y=(j//4)*cellh+22;sheet.paste(im,(x,y));draw.text(((j%4)*cellw+9,(j//4)*cellh+5),f'Página {start+j+1}',fill='#172b3b')
 sheet.save(Q/f'contact-{start//16+1:02}.png')
A=json.loads((D/'VALIRIS_auditoria_integral.json').read_text());ids=[x['id'] for x in A['knowledge']['items']];pairs=[(x['id'],y['specialization']) for x in A['knowledge']['items'] for y in x['destinations']]
alltext='\n'.join(text)
result={'pdf_pages':len(pdf),'pdf_outline_entries':len(pdf.get_toc()),'pdf_links':sum(len(p.get_links()) for p in pdf),'pdf_characters':sum(sizes),'minimum_text_characters':min(sizes),'page_issues':issues,'rendered_every_page':True,'contact_sheets':len(list(Q.glob('contact-*.png'))),'knowledge_ids':len(ids),'knowledge_unique_ids':len(set(ids)),'destination_pairs':len(pairs),'destination_unique_pairs':len(set(pairs)),'contract_ids':len(A['contracts']['items']),'all_knowledge_ids_in_pdf':all(x in alltext for x in ids),'all_contract_ids_in_pdf':all(x['id'] in alltext for x in A['contracts']['items']),'all_new_cases_in_pdf':all(x['id'] in alltext for x in A['new_experiments']['cases']),'coverage_counts':A['coverage']['counts_by_file_revision']}
(Q/'checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False,indent=2))
