const path=require('node:path');
const {observe,observationOutput}=require(process.argv[2]);
observe(async({browser})=>{
 if(process.argv[3]==='close') { const original=browser.close.bind(browser); browser.close=async()=>{await original();throw new Error('Deliberate browser-close rejection after real closure');}; return; }
 await browser.newContext(); throw new Error('Deliberate observation setup failure');
},{lifecyclePath:path.join(observationOutput('fixture'),'observation.json')}).catch(()=>{process.exitCode=1;});
