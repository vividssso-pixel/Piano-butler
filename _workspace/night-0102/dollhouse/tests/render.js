const fs=require('fs'), vm=require('vm');
const ctx={window:{},document:{},console, Math, Set, Object, Array, JSON, Number, String};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(process.argv[2],'utf8')+'\n'+fs.readFileSync('kit/armswing.js','utf8').replace('function pbfArmSwing','globalThis.pbfArmSwing = function')+'\n'+fs.readFileSync('kit/wu.js','utf8').replace('function wuRagdoll','globalThis.wuRagdoll = function'), ctx);
const out=[];
for (const ph of [null,0.25,0.75,0.5]) out.push(vm.runInContext(`penSvg(wuRagdoll(${ph},'girl'),{vb:[0,0,150,172]})`,ctx));
out.push(vm.runInContext(`penSvg(wuRagdoll(null,'boy'),{vb:[0,0,150,172]})`,ctx));
fs.writeFileSync('r.html','<html><body style="margin:0;background:#eef">'+out.map(s=>'<div style="display:inline-block;width:300px;height:344px;background:#fff;margin:4px">'+s.replace('<svg ','<svg width="300" height="344" ')+'</div>').join('')+'</body></html>');
