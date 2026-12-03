from pathlib import Path
import json
from playwright.sync_api import sync_playwright
R=Path('/workspace/scratch/55235b97f453/audit-valiris-rc1');Q=R/'technical/deliverable-review';P=R/'deliverables/VALIRIS_registro_auditoria.html'
errors=[];results={}
with sync_playwright() as s:
 b=s.chromium.launch(executable_path='/usr/bin/chromium',headless=True)
 page=b.new_page(viewport={'width':1360,'height':1000},device_scale_factor=1)
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(P.as_uri(),wait_until='load')
 page.screenshot(path=str(Q/'html-desktop.png'),full_page=False)
 for section,expected in [('hallazgos',8),('conocimiento',62),('contratos',54),('pruebas',13)]:
  page.locator(f'button[data-tab="{section}"]').click()
  visible=page.locator(f'#{section} .record:visible').count();results[section]={'visible':visible,'expected':expected,'pass':visible==expected}
 page.locator('button[data-tab="conocimiento"]').click();page.locator('#q').fill('CE-F32');visible=page.locator('#conocimiento .record:visible').count();results['search_F32']={'visible':visible,'pass':visible==1}
 page.locator('#conocimiento .record:visible details').first.click();page.screenshot(path=str(Q/'html-knowledge-filter.png'),full_page=False)
 page.locator('#clear').click();page.locator('#sp').select_option('P07');v=page.locator('#conocimiento .record:visible').count();results['filter_P07']={'visible':v,'pass':0<v<62}
 page.locator('#clear').click();page.locator('#q').fill('zzzznonexistent');results['empty_state']={'pass':page.locator('#empty').is_visible() and page.locator('#conocimiento .record:visible').count()==0}
 page.set_viewport_size({'width':390,'height':844});page.locator('#clear').click();page.locator('button[data-tab="hallazgos"]').click();page.screenshot(path=str(Q/'html-mobile.png'),full_page=False)
 overflow=page.evaluate('document.documentElement.scrollWidth > window.innerWidth');results['mobile_horizontal_overflow']={'observed':overflow,'pass':not overflow}
 b.close()
result={'browser':'system Chromium through Playwright for local artifact verification','console_errors':errors,'checks':results,'all_pass':not errors and all(x['pass'] for x in results.values())}
(Q/'html-checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(json.dumps(result,ensure_ascii=False,indent=2))
