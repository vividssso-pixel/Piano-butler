const _supabase = supabase.createClient("http://fake", "fake");
async function requireAuth() { const { data: { session } } = await _supabase.auth.getSession(); return session; }
async function signOut() {}
