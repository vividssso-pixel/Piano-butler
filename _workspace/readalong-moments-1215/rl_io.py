"""Read & listen data blocks (const CH, const REG) read and written so they round-trip byte for byte."""
import json
def get(s, name):
    i = s.index('const ' + name + ' = ') + len('const ' + name + ' = '); v, n = json.JSONDecoder().raw_decode(s[i:])
    if json.dumps(v, ensure_ascii=False, separators=(', ', ': ')) != s[i:i + n]: raise SystemExit(name + ' does not round-trip')
    return v, i, n
def put(s, name, v):
    _, i, n = get(s, name); return s[:i] + json.dumps(v, ensure_ascii=False, separators=(', ', ': ')) + s[i + n:]
