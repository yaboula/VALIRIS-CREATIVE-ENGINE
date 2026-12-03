/* Local authored-app observation helper. No remote session or browser-policy bypass. */
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');
const missionRoot = path.resolve(__dirname, '..');
const types = {'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'text/javascript; charset=utf-8','.mjs':'text/javascript; charset=utf-8','.json':'application/json; charset=utf-8','.svg':'image/svg+xml','.png':'image/png','.webm':'video/webm','.txt':'text/plain; charset=utf-8'};
async function observe(run, options={}) {
  const root = path.resolve(options.root || missionRoot);
  const server = http.createServer((req,res)=>{
    let filename;
    try {const pathname=decodeURIComponent(new URL(req.url,'http://localhost').pathname);filename=path.resolve(root,'.'+pathname);if(filename!==root&&!filename.startsWith(root+path.sep))throw new Error('outside');if(fs.existsSync(filename)&&fs.statSync(filename).isDirectory())filename=path.join(filename,'index.html');const body=fs.readFileSync(filename);res.writeHead(200,{'Content-Type':types[path.extname(filename)]||'application/octet-stream','Cache-Control':'no-store'});res.end(body);}
    catch {res.writeHead(404,{'Content-Type':'text/plain'});res.end('Not found');}
  });
  await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
  let browser;
  try {
    const executablePath=process.env.BROWSER_EXECUTABLE || (fs.existsSync('/tmp/chromium')?'/tmp/chromium':undefined);
    browser=await chromium.launch({headless:true,...(executablePath?{executablePath}:{})});
    return await run({browser,baseURL:`http://127.0.0.1:${server.address().port}`,root,version:browser.version()});
  } finally {if(browser)await browser.close();await new Promise(resolve=>server.close(resolve));}
}
module.exports={observe,missionRoot};
