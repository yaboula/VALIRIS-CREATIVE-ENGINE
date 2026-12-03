/* Optional Linux runtime used in this execution environment. Does not launch with serverless flags. */
const fs=require('node:fs');
(async()=>{
  const {default:chromium}=await import('@sparticuz/chromium');
  const executablePath=await chromium.executablePath();
  if(!fs.existsSync(executablePath))throw new Error('Browser executable was not materialized');
  console.log(JSON.stringify({executablePath,next:'Set BROWSER_EXECUTABLE for browser.cjs or VALIRIS_BROWSER_PATH for motion-position.test.cjs; launching and observing remain separate checks.'},null,2));
})().catch(error=>{console.error(error.message);process.exitCode=1;});
