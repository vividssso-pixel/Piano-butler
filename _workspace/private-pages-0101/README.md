# Private piece pages (1 Jan 2027, her "비공개 저장소 작업을 지금 하고 유료셋업 지금 할 수있는만큼 하고 갈거야")

Before: every locked piece page (16 pages, 8 pieces) was published WHOLE on thepianobutler.com; `lib/pb-lock.js` only hid the
other pieces, so anyone could read them in the page source. (The GitHub repository itself is private: measured 1 Jan 2027,
her Chrome, `octolytics-dimension-repository_public` = false.)

Now, at deploy (`.github/build-site.py` + `.github/pb_private.py`), each page that carries `pb-lock.js data-id="piece/..."` goes out as
- `<page>.html`: a SHELL. Pieces 2 to n taken out (their sections, their score lines `D.lines[1..]`, their notes, the practice joins
  `D.joins.jN`) and the check questions; everything a visitor saw before stays (piece 1, the price, the map, the words list).
  The shell's inline scripts are wrapped in `if(!window.pbSwap){...}`; its lock tag gets `data-full="<page>.pbx" data-v="<16 hex>"`
  and asks for `pb-lock.js?v=0101s`.
- `<page>.pbx`: the full page, AES-256-GCM (12-byte nonce, ciphertext + tag). Key = HMAC-SHA256(secret, "<id>|<v>").

`pb-lock.js` in a shell: when the database says yes (`pb_can_open`: her student's link, the buyer's link or signed-in email,
her own account) it asks `pb_page_key` (migration S), keeps the key on the device (`pb_piece_key_v1:<id>`), and reloads.
On that load it hides the shell, blocks the shell's listeners, decrypts the .pbx and writes the full page in. The full page's
own pb-lock then checks again; a refund or a switched-off link locks it and forgets the key.
The piece pages' sources, generators and analysis/ files are NOT changed: Library windows go on as before.

## Her steps, in this order (the order matters)
1. Supabase > SQL Editor: all of `migrations/2027-01-01_phaseS_private-piece-pages.sql` > Run.
2. Terminal: `openssl rand -hex 32` and copy the 64 characters (this is the secret: not into chat, mail or a file).
3. Supabase > SQL Editor, with those 64 characters in place of SECRET:
   `insert into pb_private.page_secret(id, secret) values (1, 'SECRET') on conflict (id) do update set secret = excluded.secret, set_at = now();`
4. GitHub > the repository > Settings > Secrets and variables > Actions > New repository secret: name `PB_PAGE_SECRET`, the same 64 characters.
5. Push. The deploy log (Actions > the newest run > "Choose the public files") says "16 paid pages published as a shell + the full page encrypted".
6. Check (the room or she): a piece page signed out shows piece 1 and the price, and its page source has no piece 2;
   her own account, or a student's link, opens everything.

If she pushes before step 4, nothing changes: the pages go out whole, as before (the log says so).
If step 4 is done but not 1-3, students and buyers would see only piece 1: so 1-3 first.
To change the secret later: steps 2-5 again (every kept key on devices stops working; those devices ask once more).

## Checked
- `_workspace/sql-tests/phaseS-sqltest.mjs` 18 / 18 (PGlite + pgcrypto, on J, N, O, P, Q): the key equals Node's HMAC; student, buyer's
  link, signed-in buyer: key; visitor, made-up link, other account, other piece, refunded, bad version, non-piece id: none;
  no secret yet: none; anon / authenticated cannot read or change the secret; runs twice.
- `t-private.js` in cloud Chromium (Google Chrome), all 16 pages at 390 and 1280, database mocked: see the commit message for the count.
- `build-site.py` with and without the secret on a git copy of the site: 16 shells + 16 .pbx / 16 pages whole with a NOTE; the
  reference check and the owner-not-counted line as before.
Not checked: the real Supabase (migration S is hers), a real phone, Safari (crypto.subtle is in every browser this site supports).

## Known limits
- Someone with a student's link or a purchase can still save the page they were given: that is the same as a book.
- Older-frame pages (Rondo K. 545, Clair de lune, BWV 906, Chopin étude) carry no lock and are not sealed (held, not linked).
- A buyer's or student's first open takes one extra reload. GA counts that page view twice for them.
