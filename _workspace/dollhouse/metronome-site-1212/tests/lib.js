const fs=require('fs');
const R=fs.readFileSync(__dirname+'/node_modules/react/umd/react.production.min.js','utf8'),D=fs.readFileSync(__dirname+'/node_modules/react-dom/umd/react-dom.production.min.js','utf8');
exports.route=async(ctx,net)=>{await ctx.route('**/*',r=>{const u=r.request().url();if(net)net.push(u);
 if(u.includes('cdnjs.cloudflare.com')&&u.includes('react-dom'))return r.fulfill({body:D,contentType:'application/javascript'});
 if(u.includes('cdnjs.cloudflare.com')&&u.includes('react'))return r.fulfill({body:R,contentType:'application/javascript'});
 if(!u.startsWith('http://localhost'))return r.abort();return r.continue();});};
