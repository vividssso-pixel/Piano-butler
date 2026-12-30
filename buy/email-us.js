/* "Email us" on the shop's pages (her 30 Dec 2026, 17:03: a button, no address on the page). Any <button class="mailus"> opens the form;
   it goes out through Web3Forms, as the home page's contact form does (privacy.html names it). KEY is Web3Forms' public form key, not a secret:
   it decides which inbox gets the message. To change the inbox, make a new key at web3forms.com with that email and put it here. */
(function () {
  'use strict';
  var KEY = '1905cf40-5bcd-463a-87dd-c9d5ee673f56';
  var css = document.createElement('style');
  css.textContent = '.mailus{font:inherit;font-weight:700;color:var(--ink);background:none;border:0;padding:10px 0;margin:-10px 0;text-decoration:underline;text-underline-offset:3px;cursor:pointer}.mailus:focus-visible,#mail button:focus-visible{outline:3px solid var(--ink);outline-offset:2px}' +
    '#mail{border:1.5px solid var(--line);border-radius:16px;padding:22px;width:min(440px,calc(100vw - 24px));max-height:calc(100dvh - 24px);overflow:auto;color:var(--ink);background:#fff;font-size:15px;line-height:1.5}#mail::backdrop{background:rgba(38,41,107,.4)}' +
    '#mail h2{font-family:"Playfair Display",Georgia,serif;font-size:24px;margin:0 0 4px}#mail p{margin:0 0 14px;color:var(--soft);font-size:14px}#mail label{display:block;font-weight:700;font-size:14px;margin-bottom:12px}' +
    '#mail input:not([type=checkbox]),#mail textarea{display:block;width:100%;margin-top:5px;font:inherit;font-weight:400;font-size:16px;color:var(--ink);background:#fff;border:1.5px solid #cfcfe2;border-radius:10px;padding:10px 12px}#mail textarea{min-height:110px;resize:vertical}#mail input:focus,#mail textarea:focus{outline:2px solid var(--ink);outline-offset:0}' +
    '#mail .bt{display:flex;gap:10px;align-items:center}#mail .bt button{font:inherit;font-weight:800;border-radius:99px;padding:11px 22px;cursor:pointer;border:1.5px solid var(--ink);background:#fff;color:var(--ink)}#mail .bt .go{background:var(--coral);border-color:var(--coral);color:#fff}#mail .bt button[disabled]{opacity:.55;cursor:wait}#mail .bad{color:var(--warn);font-weight:600}#mail .hp{display:none}';
  document.head.appendChild(css);
  var d = document.createElement('dialog'); d.id = 'mail'; d.setAttribute('aria-labelledby', 'mailH');
  d.innerHTML = '<form><h2 id="mailH">Email us</h2><p>Tell us what happened. We answer by email.</p>' +
    '<label>Your email<input name="email" type="email" required maxlength="200" autocomplete="email"></label>' +
    '<label>Message<textarea name="message" required maxlength="3000"></textarea></label>' +
    '<input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">' +
    '<p>If you bought a book, use the email you paid with. Please do not write card numbers here.</p><p class="bad" role="alert" hidden></p>' +
    '<div class="bt"><button class="go" type="submit">Send</button><button class="no" type="button">Close</button></div></form>' +
    '<div class="ok" hidden><h2>Sent</h2><p>Thank you. We will answer by email.</p><div class="bt"><button class="no" type="button">Close</button></div></div>';
  document.body.appendChild(d);
  var f = d.querySelector('form'), ok = d.querySelector('.ok'), bad = d.querySelector('.bad'), go = d.querySelector('.go');
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('.mailus')) { f.hidden = false; ok.hidden = true; bad.hidden = true; d.showModal(); }
    else if (e.target === d || (e.target.closest && e.target.closest('#mail .no'))) d.close();
  });
  f.addEventListener('submit', async function (e) {
    e.preventDefault(); if (go.disabled) return;
    go.disabled = true; go.textContent = 'Sending…'; bad.hidden = true;
    var h = document.getElementById('h') || document.querySelector('h1'), ctl = new AbortController(), tm = setTimeout(function () { ctl.abort(); }, 15000), sent = false;
    try {   // the page's name and what it said, never its address: a download link is private
      var r = await fetch('https://api.web3forms.com/submit', { method: 'POST', signal: ctl.signal, headers: { 'content-type': 'application/json', accept: 'application/json' },
        body: JSON.stringify({ access_key: KEY, subject: 'Piano Butler shop: a message', from_name: 'Piano Butler shop', email: f.email.value.trim(), message: f.message.value.trim(), page: document.title, page_said: h ? h.textContent : '', botcheck: f.botcheck.checked }) });
      var j = await r.json(); sent = r.ok && j.success !== false;
    } catch (x) {} finally { clearTimeout(tm); }
    go.disabled = false; go.textContent = 'Send';
    if (sent) { f.message.value = ''; f.hidden = true; ok.hidden = false; ok.querySelector('button').focus(); }
    else { bad.textContent = 'It could not be sent. Your message is still here: check the internet connection and press Send again.'; bad.hidden = false; }
  });
})();
