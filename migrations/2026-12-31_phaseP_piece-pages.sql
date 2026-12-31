-- Phase P: the paid piece pages (Director room, 31 Dec 2026; her 20:53). Run AFTER Phase N, once. Safe to run again: a level she has changed stays.
-- 'piece/*' = every piece page that asks: open to her students' links and to whoever buys a product that opens it; closed to visitors (they get piece 1).
insert into public.pb_content (id, title, level) values ('piece/*', 'Piece analysis and practice', 'bought') on conflict (id) do nothing;
