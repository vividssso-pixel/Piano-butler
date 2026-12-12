const B=require('@babel/standalone'),fs=require('fs');
for (const f of ['orig.html.jsx','new.html.jsx']) { const o=B.transform(fs.readFileSync(f,'utf8'),{presets:[['react',{runtime:'classic'}]]}).code; fs.writeFileSync(f.replace('.jsx','.js'),o); console.log(f,'ok',o.length); }
