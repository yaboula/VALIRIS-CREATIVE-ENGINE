const http=require('node:http');
const listen=http.Server.prototype.listen;
http.Server.prototype.listen=function(...args){this.once('listening',()=>console.log(JSON.stringify({fixture:'server-listening',port:this.address().port})));return listen.apply(this,args);};
require('playwright').chromium.launch=async options=>{console.log(JSON.stringify({fixture:'injected-launch-rejection',options}));throw new Error('Isolated intentional launch rejection');};
