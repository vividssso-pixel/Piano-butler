// In-memory stand-in for Supabase (made-up data only). window.__DB holds the tables; window.__STUDIO the account metadata.
(function () {
  const DB = window.__DB = window.__DB || { students: [], lesson_logs: [], lesson_overrides: [], student_links: [], lesson_requests: [], lesson_sessions: [] };
  let nid = 1000;
  const user = () => ({ id: 'u1', email: 'teacher@example.com', user_metadata: { studio: window.__STUDIO || {} } });
  function Q(table) {
    const st = { table, filters: [], op: 'select', payload: null, single: false, maybe: false };
    const q = {
      select() { return q; }, order() { return q; }, limit() { return q; }, gte(c, v) { st.filters.push(r => r[c] >= v); return q; }, lte(c, v) { st.filters.push(r => r[c] <= v); return q; },
      eq(c, v) { st.filters.push(r => String(r[c]) === String(v)); return q; }, in(c, vs) { st.filters.push(r => vs.map(String).includes(String(r[c]))); return q; },
      is(c, v) { st.filters.push(r => r[c] === v); return q; },
      insert(p) { st.op = 'insert'; st.payload = p; return q; }, update(p) { st.op = 'update'; st.payload = p; return q; },
      upsert(p) { st.op = 'upsert'; st.payload = p; return q; }, delete() { st.op = 'delete'; return q; },
      single() { st.single = true; return q; }, maybeSingle() { st.maybe = true; return q; },
      then(res, rej) { return Promise.resolve(run()).then(res, rej); },
    };
    function run() {
      const T = DB[table] = DB[table] || []; const match = r => st.filters.every(f => f(r));
      let out;
      if (st.op === 'select') out = T.filter(match).map(r => ({ ...r }));
      else if (st.op === 'insert') { const rows = (Array.isArray(st.payload) ? st.payload : [st.payload]).map(p => ({ id: 'r' + (nid++), created_at: '2026-11-01T00:00:00Z', ...p })); T.push(...rows); out = rows.map(r => ({ ...r })); }
      else if (st.op === 'update') { out = []; T.forEach(r => { if (match(r)) { Object.assign(r, st.payload); out.push({ ...r }); } }); }
      else if (st.op === 'upsert') { const p = st.payload; T.push({ id: 'r' + (nid++), ...p }); out = [p]; }
      else if (st.op === 'delete') { out = T.filter(match); DB[table] = T.filter(r => !match(r)); }
      if (st.single || st.maybe) return { data: out[0] || null, error: st.single && !out[0] ? { message: 'no row' } : null };
      return { data: out, error: null };
    }
    return q;
  }
  const client = { from: Q, auth: { getSession: () => Promise.resolve({ data: { session: { user: user() } } }), getUser: () => Promise.resolve({ data: { user: user() } }),
    updateUser: ({ data }) => { if (data && data.studio) window.__STUDIO = data.studio; return Promise.resolve({ data: { user: user() }, error: null }); }, signOut: () => Promise.resolve({}) },
    channel() { return { on() { return this; }, subscribe() { return this; } }; }, removeChannel() {} };
  window.supabase = { createClient: () => client };
})();
