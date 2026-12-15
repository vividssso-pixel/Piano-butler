const http=require('http'),fs=require('fs'),path=require('path');const root=process.argv[2],port=+process.argv[3];
const T={'.html':'text/html; charset=utf-8','.svg':'image/svg+xml','.mp3':'audio/mpeg','.json':'application/json','.woff2':'font/woff2','.js':'text/javascript','.webp':'image/webp','.pdf':'application/pdf','.png':'image/png'};
http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);let f=path.join(root,p);if(!f.startsWith(root)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}
const st=fs.statSync(f),ty=T[path.extname(f)]||'application/octet-stream',rg=q.headers.range;
if(rg){const m=/bytes=(\d*)-(\d*)/.exec(rg);let s=+m[1]||0,e=m[2]?+m[2]:st.size-1;r.writeHead(206,{'Content-Type':ty,'Content-Range':`bytes ${s}-${e}/${st.size}`,'Accept-Ranges':'bytes','Content-Length':e-s+1});fs.createReadStream(f,{start:s,end:e}).pipe(r)}
else{r.writeHead(200,{'Content-Type':ty,'Content-Length':st.size,'Accept-Ranges':'bytes'});fs.createReadStream(f).pipe(r)}}).listen(port);
