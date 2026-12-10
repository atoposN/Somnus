#!/usr/bin/env python3
"""
Somnus Local Desktop Server (Zero External Dependencies — Python 3.10–3.13+)
- Launches Somnus as a local desktop app at http://127.0.0.1:8765
- Automatically syncs browser state (papers, collections, structured notes, V1-Cortex gates) to disk under ./data/
- Bridges live local Zotero 7 Desktop API (http://127.0.0.1:23119/api/users/0/...) when Zotero is running locally!
"""
import argparse
import http.server
import json
import os
import shutil
import subprocess
import sys
import urllib.request
import webbrowser
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
DOCS_DIR = ROOT_DIR / "docs"
DATA_DIR = ROOT_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)
STATE_FILE = DATA_DIR / "somnus_workspace_state.json"

DISK_SYNC_BRIDGE_JS = """
<script>
// Injected exclusively by local app.py desktop server for real disk persistence & Zotero 7 Desktop sync
(function() {
  async function pullDiskState() {
    try {
      const r = await fetch('/api/state');
      if (!r.ok) return;
      const disk = await r.json();
      if (disk && disk.hasState) {
        if (disk.papers) localStorage.setItem('mouse_nrem_tc_workbench_en_v4', JSON.stringify(disk.papers));
        if (disk.notes) localStorage.setItem('somnus_structured_notes_v2', JSON.stringify(disk.notes));
        if (disk.collections) localStorage.setItem('somnus_zotero_collections_v1', JSON.stringify(disk.collections));
        if (disk.gates) localStorage.setItem('mouse_nrem_v1_gates_v1', JSON.stringify(disk.gates));
        if (disk.ownerAuth) localStorage.setItem('somnus_owner_auth_v1', JSON.stringify(disk.ownerAuth));
        if (disk.encryptedVault) localStorage.setItem('somnus_encrypted_vault_v1', JSON.stringify(disk.encryptedVault));
      }
    } catch (e) {}
  }

  let pushTimer = null;
  const origSetItem = Storage.prototype.setItem;
  Storage.prototype.setItem = function(key, val) {
    origSetItem.apply(this, arguments);
    if (pushTimer) clearTimeout(pushTimer);
    pushTimer = setTimeout(() => {
      try {
        const payload = {
          papers: JSON.parse(localStorage.getItem('mouse_nrem_tc_workbench_en_v4') || 'null'),
          notes: JSON.parse(localStorage.getItem('somnus_structured_notes_v2') || 'null'),
          collections: JSON.parse(localStorage.getItem('somnus_zotero_collections_v1') || 'null'),
          gates: JSON.parse(localStorage.getItem('mouse_nrem_v1_gates_v1') || 'null'),
          ownerAuth: JSON.parse(localStorage.getItem('somnus_owner_auth_v1') || 'null'),
          encryptedVault: JSON.parse(localStorage.getItem('somnus_encrypted_vault_v1') || 'null')
        };
        fetch('/api/state', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify(payload)
        }).catch(() => {});
      } catch (e) {}
    }, 400);
  };

  pullDiskState();
})();
</script>
"""


class SomnusHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DOCS_DIR), **kwargs)

    def log_message(self, fmt, *args):
        sys.stdout.write("[Somnus] " + (fmt % args) + "\n")

    def _send_json(self, obj, code=200):
        raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            html_text = (DOCS_DIR / "index.html").read_text(encoding="utf-8")
            injected = html_text.replace("</body>", DISK_SYNC_BRIDGE_JS + "\n</body>", 1).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(injected)))
            self.end_headers()
            self.wfile.write(injected)
            return

        if self.path == "/api/state":
            if STATE_FILE.exists():
                data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
                data["hasState"] = True
                self._send_json(data)
            else:
                self._send_json({"hasState": False})
            return

        if self.path == "/api/zotero-desktop-ping":
            # Optional bridge to Zotero 7 local API (Settings -> Advanced -> Allow other applications on this computer to communicate with Zotero)
            try:
                req = urllib.request.Request("http://127.0.0.1:23119/api/users/0/collections?format=json")
                with urllib.request.urlopen(req, timeout=3) as resp:
                    cols = json.loads(resp.read().decode("utf-8"))
                self._send_json({"connected": True, "collectionsCount": len(cols), "collections": cols})
            except Exception as exc:
                self._send_json({"connected": False, "error": str(exc)})
            return

        super().do_GET()

    def do_POST(self):
        if self.path == "/api/state":
            length = int(self.headers.get("Content-Length", "0"))
            body = self.rfile.read(length).decode("utf-8")
            parsed = json.loads(body)
            STATE_FILE.write_text(json.dumps(parsed, ensure_ascii=False, indent=2), encoding="utf-8")
            self._send_json({"ok": True, "savedTo": str(STATE_FILE)})
            return
        self._send_json({"error": "Unknown endpoint"}, code=404)


def open_native_app_window(url: str):
    """Attempt to launch Chrome/Edge in clean chromeless --app mode on Windows/macOS/Linux; fall back to default browser."""
    candidates = [
        "msedge",
        "chrome",
        "google-chrome",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    for exe in candidates:
        resolved = shutil.which(exe) or (exe if os.path.exists(exe) else None)
        if resolved:
            try:
                subprocess.Popen([resolved, f"--app={url}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                return
            except Exception:
                pass
    webbrowser.open(url)


def main():
    parser = argparse.ArgumentParser(description="Launch Somnus Desktop Server")
    parser.add_argument("--host", default="127.0.0.1", help="Bind address (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8765, help="Port number (default: 8765)")
    parser.add_argument("--no-browser", action="store_true", help="Do not auto-open desktop window")
    args = parser.parse_args()

    url = f"http://{args.host}:{args.port}"
    server = http.server.ThreadingHTTPServer((args.host, args.port), SomnusHandler)
    print(f"============================================================")
    print(f"  Somnus Desktop OS running at: {url}")
    print(f"  Persistent workspace file: {STATE_FILE}")
    print(f"  Press Ctrl+C to stop.")
    print(f"============================================================")

    if not args.no_browser:
        open_native_app_window(url)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Somnus...")
        server.server_close()


if __name__ == "__main__":
    main()
