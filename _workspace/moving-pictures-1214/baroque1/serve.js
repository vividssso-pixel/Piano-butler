// a static server with Range support (audio seeking), for the checks:  node serve.js <root> <port>
const http=require('http'),fs=require('fs'),path=require('path');const root=process.argv[2],port=+process.argv[3]||8765;
const T={'.html':'text/html','.js':'text/javascript','.mp3':'audio/mpeg','.svg':'image/svg+xml','.webp':'image/webp','.woff2':'font/woff2','.png':'image/png','.css':'text/css','.json':'application/json'};
http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.stat(f,(e,st)=>{if(e||!st.isFile()){r.writeHead(404);return r.end()}
 const ty=T[path.extname(f)]||'application/octet-stream',rg=q.headers.range;
 if(rg){const m=/bytes=(\d*)-(\d*)/.exec(rg);let a=m[1]?+m[1]:0,b=m[2]?+m[2]:st.size-1;r.writeHead(206,{'Content-Type':ty,'Accept-Ranges':'bytes','Content-Range':`bytes ${a}-${b}/${st.size}`,'Content-Length':b-a+1});fs.createReadStream(f,{start:a,end:b}).pipe(r)}
 else{r.writeHead(200,{'Content-Type':ty,'Accept-Ranges':'bytes','Content-Length':st.size});fs.createReadStream(f).pipe(r)}})}).listen(port);
