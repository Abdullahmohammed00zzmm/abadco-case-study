const {PNG} = require('pngjs')
const jsQR = require('jsqr')
const fs = require('fs')
for (const file of process.argv.slice(2)) {
 const {data,width,height}=PNG.sync.read(fs.readFileSync(file))
 const target=jsQR(new Uint8ClampedArray(data),width,height)?.data
 console.log(file,target)
 if(target!=='https://wa.me/967772975212') throw Error('Unexpected WhatsApp URL')
}
