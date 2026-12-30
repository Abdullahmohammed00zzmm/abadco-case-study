const {bundle}=require('@remotion/bundler')
const {openBrowser,renderStill,selectComposition}=require('@remotion/renderer')
const path=require('path')
async function run(){
const serveUrl=await bundle({entryPoint:path.resolve('src/index.tsx'),publicDir:path.resolve('abadco/assets')})
const puppeteerInstance=await openBrowser('chrome',{browserExecutable:process.env.BROWSER_BIN})
try{
const composition=await selectComposition({serveUrl,id:'Abadco',puppeteerInstance})
for(const frame of [90,235,355,595,799,1030,1450,1710,1880,2085,2205,2510,2810,3068,3150,3368,3600,3690,3850,4089,4239,4460,4560,4938,5100]){
await renderStill({serveUrl,composition,puppeteerInstance,frame,output:'output/'+frame+'.png',scale:.5})
}
}finally{await puppeteerInstance.close({silent:true})}
}
run().catch(e=>{console.error(e);process.exit(1)})
