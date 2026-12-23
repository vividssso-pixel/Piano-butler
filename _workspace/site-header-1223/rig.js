const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const NM='/home/claude/hd/node_modules';const R=p=>fs.readFileSync(path.join(NM,p));
const T={'.html':'text/html','.js':'text/javascript','.json':'application/json','.css':'text/css'};
const FONTCSS=[700,800,900].map(w=>`@font-face{font-family:'Playfair Display';font-weight:${w};src:url(http://pb.test/__f/playfair-display/files/playfair-display-latin-${w}-normal.woff2) format('woff2')}`).join('')+[400,600,700].map(w=>`@font-face{font-family:'Inter';font-weight:${w};src:url(http://pb.test/__f/inter/files/inter-latin-${w}-normal.woff2) format('woff2')}`).join('');
async function open(b,dir,pagePath,w,h,sel){
 const ctx=await b.newContext({viewport:{width:w,height:h||900},deviceScaleFactor:w<500?2:1});const p=await ctx.newPage();p._errs=[];p._api=0;
 p.on('pageerror',e=>p._errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/net::ERR|Failed to load resource/.test(m.text()))p._errs.push('console: '+m.text());});
 await p.route('**/*',r=>{const u=r.request().url();
  if(/react-dom[@/]/.test(u))return r.fulfill({body:R('react-dom/umd/react-dom.production.min.js'),contentType:'text/javascript'});
  if(/\/react[@/]/.test(u))return r.fulfill({body:R('react/umd/react.production.min.js'),contentType:'text/javascript'});
  if(u.includes('babel'))return r.fulfill({body:R('@babel/standalone/babel.min.js'),contentType:'text/javascript'});
  if(u.includes('tailwindcss'))return r.fulfill({body:R('@tailwindcss/browser/dist/index.global.js'),contentType:'text/javascript'});
  if(u.includes('fonts.googleapis.com'))return r.fulfill({body:FONTCSS,contentType:'text/css'});
  if(u.startsWith('http://pb.test/__f/'))return r.fulfill({body:R('@fontsource/'+u.split('/__f/')[1]),contentType:'font/woff2',headers:{'access-control-allow-origin':'*'}});
  if(u.includes('googleapis.com/youtube')){p._api++;return r.fulfill({contentType:'application/json',body:'{"error":{"code":403}}'});}
  if(u.startsWith('http://pb.test/')){const f=path.join('/home/claude/s3',dir,decodeURIComponent(new URL(u).pathname));if(fs.existsSync(f)&&fs.statSync(f).isFile())return r.fulfill({body:fs.readFileSync(f),contentType:T[path.extname(f)]||'text/plain'});return r.fulfill({status:404,body:''});}
  return r.abort();});
 await p.goto('http://pb.test/'+pagePath);await p.waitForSelector(sel||'header.pbh,body',{timeout:30000});await p.waitForTimeout(1200);
 await p.evaluate(()=>{document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(a&&!a.closest('.pbv'))e.preventDefault();});});
 return [ctx,p];}
module.exports={open};
