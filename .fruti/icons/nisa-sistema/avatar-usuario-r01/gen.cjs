// node gen.cjs → avatar.html y svg/ (las ocho figuras, con y sin lentes)
const fs=require('fs'),D=__dirname,a=require('./avatar.cjs');fs.mkdirSync(D+'/svg',{recursive:true});for(const k in a.PE)for(const l of[0,1])fs.writeFileSync(`${D}/svg/${k}${l?'-lentes':''}.svg`,a('persona','',{peinado:k,lentes:l,id:k+l}));
fs.writeFileSync(D+'/avatar.html',fs.readFileSync(D+'/plantilla.html','utf8').replace('/*AVATAR*/',()=>fs.readFileSync(D+'/avatar.cjs','utf8')));
