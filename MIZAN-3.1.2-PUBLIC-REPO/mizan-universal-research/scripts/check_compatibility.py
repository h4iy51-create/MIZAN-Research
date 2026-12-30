#!/usr/bin/env python3
"""Check official compatibility documentation URLs. No network access unless --check is supplied."""
from __future__ import annotations
import argparse, hashlib, json, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, HTTPRedirectHandler, build_opener

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "compatibility" / "sources.json"
STATE = ROOT / "compatibility" / "state.json"
VERSION = (ROOT / "MIZAN_VERSION").read_text(encoding="utf-8").strip()
ALLOWED_HOSTS = {"agentskills.io", "support.google.com", "support.claude.com", "platform.claude.com", "learn.chatgpt.com", "developers.openai.com"}
MAX_BYTES = 2 * 1024 * 1024
TIMEOUT = 15

class AllowlistedRedirectHandler(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parsed = urlparse(newurl)
        if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS or parsed.username or parsed.password:
            raise ValueError("redirect target is outside the HTTPS documentation allow-list")
        return super().redirect_request(req, fp, code, msg, headers, newurl)

OPENER = build_opener(AllowlistedRedirectHandler())

def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

def check_one(item: dict, old: dict):
    url = item.get("url", "")
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS or parsed.username or parsed.password:
        return {"id": item.get("id"), "status": "rejected_url", "detail": "URL is not HTTPS on the allow-list"}
    headers = {"User-Agent": f"MIZAN-Compatibility-Monitor/{VERSION}", "Accept": "text/html,application/xhtml+xml,text/plain"}
    if old.get("etag"):
        headers["If-None-Match"] = old["etag"]
    if old.get("last_modified"):
        headers["If-Modified-Since"] = old["last_modified"]
    req = Request(url, headers=headers, method="GET")
    try:
        with OPENER.open(req, timeout=TIMEOUT) as response:
            data = response.read(MAX_BYTES + 1)
            if len(data) > MAX_BYTES:
                return {"id": item["id"], "status": "too_large", "detail": f"Response exceeded {MAX_BYTES} bytes"}
            digest = hashlib.sha256(data).hexdigest()
            status = "new" if not old else ("changed" if old.get("sha256") != digest else "unchanged")
            return {"id": item["id"], "status": status, "http_status": response.status,
                    "sha256": digest, "etag": response.headers.get("ETag"),
                    "last_modified": response.headers.get("Last-Modified"), "final_url": response.geturl()}
    except Exception as exc:
        code = getattr(exc, "code", None)
        if code == 304:
            return {"id": item["id"], "status": "unchanged", "http_status": 304,
                    "sha256": old.get("sha256"), "etag": old.get("etag"), "last_modified": old.get("last_modified")}
        return {"id": item.get("id"), "status": "error", "http_status": code,
                "detail": type(exc).__name__ + ": " + str(exc)[:240]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Explicitly allow HTTPS requests to listed official documentation")
    parser.add_argument("--update-state", action="store_true", help="Save observed hashes/headers after review; does not edit COMPATIBILITY.md")
    parser.add_argument("--report", type=Path, help="Write JSON report to this path")
    args = parser.parse_args()
    if not args.check:
        parser.error("No network requests are made by default. Pass --check to check the allow-listed official URLs.")
    inventory = load_json(SOURCES)
    state = load_json(STATE) if STATE.exists() else {"schema_version": 1, "sources": {}}
    results = [check_one(item, state.get("sources", {}).get(item["id"], {})) for item in inventory["sources"]]
    report = {"checked_at": datetime.now(timezone.utc).isoformat(), "results": results,
              "note": "HTTP/content change detection only; manually review source meaning before updating compatibility claims."}
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    print(rendered)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(rendered + "\n", encoding="utf-8")
    if args.update_state:
        new_state = {"schema_version": 1, "sources": dict(state.get("sources", {}))}
        for result in results:
            if result.get("status") in {"new", "changed", "unchanged"}:
                new_state["sources"][result["id"]] = {k: result.get(k) for k in ("sha256", "etag", "last_modified", "final_url") if result.get(k)}
        STATE.write_text(json.dumps(new_state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0 if all(x.get("status") in {"new", "changed", "unchanged"} for x in results) else 1

if __name__ == "__main__":
    sys.exit(main())
