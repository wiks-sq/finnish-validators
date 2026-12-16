#!/usr/bin/env python3
"""Free Finnish validators API. Stdlib only. Binds 127.0.0.1:8795 behind Apache."""
import json, os, sys, time, threading
from datetime import date, timedelta
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "lib"))
import finnish_validators as fv

PORT = int(os.environ.get("PORT", "8795"))
LIMIT, WINDOW = 60, 60  # requests per IP per minute
_hits, _lock = {}, threading.Lock()
DOCS = open(os.path.join(HERE, "docs.html"), "rb").read()

def limited(ip):
    now = time.time()
    with _lock:
        if len(_hits) > 10000:
            _hits.clear()
        h = [t for t in _hits.get(ip, []) if now - t < WINDOW]
        h.append(now); _hits[ip] = h
        return len(h) > LIMIT

def api(path, q):
    g = lambda k: (q.get(k) or [""])[0].strip()
    parts = [p for p in path.split("/") if p]
    if not parts: return None
    r = parts[0]
    if r in ("ytunnus", "iban", "viitenumero", "hetu"):
        v = g("v") or (parts[1] if len(parts) > 1 else "")
        if not v: return 400, {"error": "missing parameter v"}
        f = {"ytunnus": fv.validate_y_tunnus, "iban": fv.validate_iban_fi,
             "viitenumero": fv.validate_viitenumero, "hetu": fv.validate_hetu}[r]
        return 200, {"input": v, "valid": bool(f(v))}
    if r == "viitenumero-generate":
        b = g("base")
        try: return 200, {"base": b, "viitenumero": fv.generate_viitenumero(b)}
        except Exception: return 400, {"error": "base must be 3-19 digits"}
    if r == "holidays":
        try:
            y = int(parts[1] if len(parts) > 1 else g("year"))
            assert 1583 <= y <= 9999
        except Exception: return 400, {"error": "year must be 1583-9999"}
        return 200, {"year": y, "holidays": fv.holidays(y)}
    if r == "business-days":
        try:
            d = date.fromisoformat(g("date")); out = {"date": d.isoformat(),
                "is_business_day": fv.is_business_day(d), "is_holiday": fv.is_holiday(d)}
            if g("end"):
                e = date.fromisoformat(g("end"))
                if (e - d).days > 3660 or e < d: return 400, {"error": "end must be >= date, max 10 years"}
                n = sum(fv.is_business_day(d + timedelta(i)) for i in range((e - d).days + 1))
                out = {"start": d.isoformat(), "end": e.isoformat(), "business_days_inclusive": n}
            if g("add"):
                n = int(g("add")); assert abs(n) <= 3650
                c, s = d, (1 if n >= 0 else -1)
                while n:
                    c += timedelta(s)
                    if fv.is_business_day(c): n -= s
                out["result_date"] = c.isoformat()
            return 200, out
        except Exception: return 400, {"error": "use date=YYYY-MM-DD and optionally end=YYYY-MM-DD or add=N"}
    return 404, {"error": "not found"}

class H(BaseHTTPRequestHandler):
    server_version = "fi-validators"
    def log_message(self, *a): pass
    def send(self, code, body, ct="application/json; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ct); self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "public, max-age=300")
        self.end_headers()
        if self.command != "HEAD": self.wfile.write(body)
    def handle_req(self):
        ip = (self.headers.get("X-Forwarded-For") or self.client_address[0]).split(",")[-1].strip()
        u = urlparse(self.path)
        if u.path in ("/", "/docs"):
            return self.send(200, DOCS, "text/html; charset=utf-8")
        if u.path == "/health": return self.send(200, b'{"ok":true}')
        if limited(ip):
            return self.send(429, b'{"error":"rate limit: 60 requests/minute"}')
        code, obj = api(u.path, parse_qs(u.query)) or (404, {"error": "not found"})
        self.send(code, json.dumps(obj, ensure_ascii=False).encode())
    do_GET = do_HEAD = handle_req

if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
