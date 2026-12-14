// shared helpers: route pb.test to a site dir, react from node_modules, everything else 204
const path = require('path'), fs = require('fs');
const NM = '/home/claude/k/node_modules';
const types = { '.js': 'text/javascript', '.html': 'text/html', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml' };
async function route(ctx, dir) {
  await ctx.route('**/*', r => { const u = r.request().url();
    if (u.includes('react-dom.production.min.js')) return r.fulfill({ path: path.join(NM, 'react-dom/umd/react-dom.production.min.js'), contentType: 'text/javascript' });
    if (u.includes('react.production.min.js')) return r.fulfill({ path: path.join(NM, 'react/umd/react.production.min.js'), contentType: 'text/javascript' });
    if (u.startsWith('http://pb.test/')) { let pn = decodeURIComponent(new URL(u).pathname); let f = path.join(dir, pn); if (!fs.existsSync(f) || !fs.statSync(f).isFile()) f = path.join('/home/claude/k/site', pn);
      if (fs.existsSync(f) && fs.statSync(f).isFile()) return r.fulfill({ path: f, contentType: types[path.extname(f)] || 'application/octet-stream' }); return r.fulfill({ status: 404, body: '' }); }
    return r.fulfill({ status: 204, body: '' }); });
}
module.exports = { route };
