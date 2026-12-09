"""Testa servidores MCP remotos (Streamable HTTP) sem login: initialize + tools/list (+ uma chamada opcional).
uso: python testa_mcp.py URL [URL ...]
"""
import json, sys, urllib.request

PV = "2025-06-18"


def post(url, body, sid=None):
    h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
         "MCP-Protocol-Version": PV, "User-Agent": "mcp-test-client/1.0"}
    if sid:
        h["Mcp-Session-Id"] = sid
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=h, method="POST")
    with urllib.request.urlopen(req, timeout=40) as r:
        raw = r.read().decode("utf-8", "ignore")
        sid = r.headers.get("Mcp-Session-Id") or sid
        ct = r.headers.get("Content-Type", "")
    if "event-stream" in ct:
        datas = [l[5:].strip() for l in raw.splitlines() if l.startswith("data:")]
        msg = json.loads(datas[-1]) if datas else {}
    else:
        msg = json.loads(raw) if raw.strip() else {}
    return msg, sid


def testa(url, call=None):
    print("=" * 70, "\n", url)
    try:
        m, sid = post(url, {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": PV, "capabilities": {}, "clientInfo": {"name": "teste", "version": "1"}}})
        si = m.get("result", {}).get("serverInfo", {})
        print(" initialize OK:", si.get("name"), si.get("version"), "| protocolo:", m.get("result", {}).get("protocolVersion"))
        try:
            post(url, {"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
        except Exception:
            pass
        m, sid = post(url, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}, sid)
        tools = m.get("result", {}).get("tools", [])
        print(f" {len(tools)} ferramentas:")
        for t in tools:
            ann = t.get("annotations", {})
            ro = ann.get("readOnlyHint")
            print(f"  - {t['name']}{' [readOnly]' if ro else ''}: {(t.get('description') or '').strip().splitlines()[0][:150] if t.get('description') else ''}")
        if call:
            m, sid = post(url, {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": call}, sid)
            res = m.get("result", m.get("error"))
            txt = json.dumps(res, ensure_ascii=False)
            print(" chamada", call["name"], "->", txt[:700])
    except Exception as e:
        print(" ERRO:", type(e).__name__, str(e)[:200])


if __name__ == "__main__":
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        url = args[i]; call = None
        if i + 1 < len(args) and args[i + 1].startswith("{"):
            call = json.loads(args[i + 1]); i += 1
        testa(url, call); i += 1
