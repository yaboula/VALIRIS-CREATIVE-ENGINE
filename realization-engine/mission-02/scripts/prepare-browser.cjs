/* Optional Linux runtime used in this execution environment. Does not launch with serverless flags. */
const fs=require('node:fs');
(async()=>{
  const {default:chromium}=await import('@sparticuz/chromium');
  const executablePath=await chromium.executablePath();
  if(!fs.existsSync(executablePath))throw new Error('Browser executable was not materialized');
  console.log(JSON.stringify({executablePath,source:'@sparticuz/chromium',next:'Set BROWSER_EXECUTABLE to this exact path for every runner. VALIRIS_BROWSER_PATH is a compatible fallback alias. Without either, the runners use the Playwright-managed Chromium. Launching and observing remain separate checks.'},null,2));
})().catch(error=>{console.error(error.message);process.exitCode=1;});
