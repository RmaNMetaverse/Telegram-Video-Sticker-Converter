#!/usr/bin/env python3
"""
Universal Telegram Sticker & Emoji Converter UI (Windows, macOS, Linux).
Zero external Python package dependencies (uses Python standard library only).
"""

import http.server
import json
import os
import platform
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import urllib.request
import webbrowser
import zipfile
import tarfile
from email.parser import BytesParser
from email.policy import default as email_default
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
LOCAL_BIN_DIR = Path.home() / ".telegram_sticker_converter" / "bin"
DEFAULT_OUTPUT_DIR = APP_DIR / "telegram_stickers"

# Ensure local bin directory is on PATH for this process
LOCAL_BIN_DIR.mkdir(parents=True, exist_ok=True)
os.environ["PATH"] = str(LOCAL_BIN_DIR) + os.pathsep + os.environ.get("PATH", "")

MAX_BYTES = 256 * 1024
BITRATES = ["400k", "300k", "220k", "150k", "100k"]

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Telegram Sticker Converter (Universal)</title>
<style>
  :root {
    --bg: #0f172a;
    --card: #1e293b;
    --border: #334155;
    --text: #f1f5f9;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --accent-hover: #0ea5e9;
    --ok: #22c55e;
    --warn: #f59e0b;
    --err: #ef4444;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: var(--bg);
    color: var(--text);
    padding: 24px;
    display: flex;
    justify-content: center;
  }
  .container {
    width: 100%;
    max-width: 760px;
    display: flex;
    flex-direction: column;
    gap: 16px;
  }
  .header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
  }
  h1 { margin: 0; font-size: 1.4rem; }
  .os-badge {
    font-size: 0.8rem;
    padding: 4px 10px;
    border-radius: 999px;
    background: var(--card);
    border: 1px solid var(--border);
    color: var(--muted);
  }
  .card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
  }
  .deps-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 10px;
    margin-top: 10px;
  }
  .dep-item {
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 12px;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }
  .dep-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-weight: 600;
  }
  .status-pill {
    font-size: 0.72rem;
    padding: 2px 8px;
    border-radius: 999px;
    font-weight: 600;
  }
  .pill-ok { background: rgba(34, 197, 94, 0.15); color: var(--ok); }
  .pill-miss { background: rgba(239, 68, 68, 0.15); color: var(--err); }
  .dep-ver { font-size: 0.78rem; color: var(--muted); word-break: break-all; }
  .dropzone {
    border: 2px dashed var(--border);
    border-radius: 10px;
    padding: 28px 16px;
    text-align: center;
    cursor: pointer;
    transition: border-color 0.15s, background 0.15s;
  }
  .dropzone.dragover {
    border-color: var(--accent);
    background: rgba(56, 189, 248, 0.08);
  }
  .file-list {
    margin-top: 12px;
    max-height: 150px;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 6px;
  }
  .file-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: var(--bg);
    padding: 6px 10px;
    border-radius: 6px;
    font-size: 0.85rem;
  }
  .row {
    display: flex;
    gap: 10px;
    align-items: center;
    flex-wrap: wrap;
    margin-top: 12px;
  }
  button {
    background: var(--accent);
    color: #0f172a;
    border: none;
    border-radius: 8px;
    padding: 9px 14px;
    font-weight: 600;
    cursor: pointer;
    font-size: 0.88rem;
  }
  button:hover:not(:disabled) { background: var(--accent-hover); }
  button:disabled { opacity: 0.5; cursor: not-allowed; }
  button.secondary {
    background: transparent;
    color: var(--text);
    border: 1px solid var(--border);
  }
  button.secondary:hover:not(:disabled) { background: rgba(255,255,255,0.05); }
  button.small { padding: 5px 10px; font-size: 0.78rem; }
  input[type="text"] {
    flex: 1;
    min-width: 200px;
    background: var(--bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px 10px;
    font-size: 0.85rem;
  }
  .log {
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 12px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 0.8rem;
    min-height: 140px;
    max-height: 240px;
    overflow-y: auto;
    white-space: pre-wrap;
    line-height: 1.45;
  }
  label.radio {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    cursor: pointer;
    font-size: 0.9rem;
  }
</style>
</head>
<body>
<div class="container">
  <div class="header">
    <h1>Telegram Sticker Converter</h1>
    <span class="os-badge" id="osBadge">Detecting OS...</span>
  </div>

  <div class="card">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
      <strong>System Dependencies</strong>
      <div style="display:flex; gap:8px;">
        <button class="secondary small" onclick="refreshStatus()">Refresh</button>
        <button class="small" id="btnInstallAll" onclick="installMissing()" style="display:none;">Install Missing</button>
      </div>
    </div>
    <div class="deps-grid" id="depsGrid"></div>
  </div>

  <div class="card">
    <div class="dropzone" id="dropzone">
      <div><strong>Drag &amp; drop video files here</strong> or click to select</div>
      <div style="font-size:0.8rem; color:var(--muted); margin-top:4px;">Supports .mp4, .webm, .mov, .mkv, .avi, .gif</div>
      <input type="file" id="fileInput" multiple accept="video/*,.webm,.mp4,.mov,.mkv,.avi,.gif" style="display:none;">
    </div>

    <div class="file-list" id="fileList"></div>

    <div class="row">
      <button class="secondary small" onclick="clearFiles()">Clear List</button>
      <label class="radio"><input type="radio" name="mode" value="sticker" checked> Sticker (512px)</label>
      <label class="radio"><input type="radio" name="mode" value="emoji"> Emoji (100x100)</label>
    </div>

    <div class="row">
      <span style="font-size:0.85rem; color:var(--muted);">Output Folder:</span>
      <input type="text" id="outputDir" value="">
    </div>

    <div class="row">
      <button id="btnConvert" onclick="convertFiles()" style="width:100%; padding:11px;">Convert to Telegram WebM</button>
    </div>
  </div>

  <div class="card">
    <strong style="display:block; margin-bottom:8px;">Log</strong>
    <div class="log" id="logBox">Ready.</div>
  </div>
</div>

<script>
let selectedFiles = [];

function log(msg) {
  const box = document.getElementById("logBox");
  box.textContent += "\n" + msg;
  box.scrollTop = box.scrollHeight;
}

function setLog(msg) {
  const box = document.getElementById("logBox");
  box.textContent = msg;
}

async function refreshStatus() {
  const res = await fetch("/api/status");
  const data = await res.json();
  document.getElementById("osBadge").textContent = `${data.os} (${data.arch})`;
  if (!document.getElementById("outputDir").value) {
    document.getElementById("outputDir").value = data.default_output_dir;
  }
  const grid = document.getElementById("depsGrid");
  grid.innerHTML = "";
  let anyMissing = false;
  for (const dep of data.dependencies) {
    if (!dep.installed) anyMissing = true;
    const div = document.createElement("div");
    div.className = "dep-item";
    div.innerHTML = `
      <div class="dep-top">
        <span>${dep.name}</span>
        <span class="status-pill ${dep.installed ? "pill-ok" : "pill-miss"}">${dep.installed ? "Installed" : "Missing"}</span>
      </div>
      <div class="dep-ver">${dep.installed ? dep.version : "Not found in PATH"}</div>
      ${!dep.installed ? `<button class="small" onclick="installTool('${dep.id}')">Install ${dep.name}</button>` : ""}
    `;
    grid.appendChild(div);
  }
  document.getElementById("btnInstallAll").style.display = anyMissing ? "inline-block" : "none";
}

async function installTool(toolId) {
  log(`Installing ${toolId}... this may take a moment.`);
  const res = await fetch("/api/install", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({tools: [toolId]})
  });
  const data = await res.json();
  for (const r of data.results) {
    log(`[${r.ok ? "OK" : "FAIL"}] ${r.tool}: ${r.message}`);
  }
  await refreshStatus();
}

async function installMissing() {
  log("Installing all missing dependencies...");
  const res = await fetch("/api/install", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({tools: ["all"]})
  });
  const data = await res.json();
  for (const r of data.results) {
    log(`[${r.ok ? "OK" : "FAIL"}] ${r.tool}: ${r.message}`);
  }
  await refreshStatus();
}

function addFiles(files) {
  for (const f of files) {
    if (!selectedFiles.some(x => x.name === f.name && x.size === f.size)) {
      selectedFiles.push(f);
    }
  }
  renderFiles();
}

function renderFiles() {
  const list = document.getElementById("fileList");
  list.innerHTML = "";
  selectedFiles.forEach((f, idx) => {
    const row = document.createElement("div");
    row.className = "file-row";
    const kb = (f.size / 1024).toFixed(1);
    row.innerHTML = `<span>${f.name} (${kb} KB)</span><button class="secondary small" onclick="removeFile(${idx})">Remove</button>`;
    list.appendChild(row);
  });
}

function removeFile(idx) {
  selectedFiles.splice(idx, 1);
  renderFiles();
}

function clearFiles() {
  selectedFiles = [];
  renderFiles();
  setLog("Ready.");
}

const dz = document.getElementById("dropzone");
const fi = document.getElementById("fileInput");
dz.addEventListener("click", () => fi.click());
fi.addEventListener("change", () => addFiles(fi.files));
dz.addEventListener("dragover", e => { e.preventDefault(); dz.classList.add("dragover"); });
dz.addEventListener("dragleave", () => dz.classList.remove("dragover"));
dz.addEventListener("drop", e => {
  e.preventDefault();
  dz.classList.remove("dragover");
  addFiles(e.dataTransfer.files);
});

async function convertFiles() {
  if (selectedFiles.length === 0) {
    alert("Please add at least one video file.");
    return;
  }
  const btn = document.getElementById("btnConvert");
  btn.disabled = true;
  const mode = document.querySelector('input[name="mode"]:checked').value;
  const outputDir = document.getElementById("outputDir").value;
  setLog(`Starting conversion (${mode} mode)...`);

  for (const file of selectedFiles) {
    log(`Uploading & converting ${file.name}...`);
    const form = new FormData();
    form.append("file", file);
    form.append("mode", mode);
    form.append("output_dir", outputDir);
    try {
      const res = await fetch("/api/convert", { method: "POST", body: form });
      const data = await res.json();
      if (data.ok) {
        log(data.message);
      } else {
        log(`[FAIL] ${file.name}: ${data.message}`);
      }
    } catch (err) {
      log(`[FAIL] ${file.name}: ${err}`);
    }
  }
  log("Done!");
  btn.disabled = false;
}

refreshStatus();
</script>
</body>
</html>
"""


def get_os_name() -> str:
    sys_name = platform.system().lower()
    if sys_name == "darwin":
        return "macOS"
    if sys_name == "windows":
        return "Windows"
    return "Linux"


def run_cmd_version(cmd: list[str]) -> tuple[bool, str]:
    exe = shutil.which(cmd[0])
    if not exe:
        return False, ""
    try:
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=10,
        )
        first_line = (proc.stdout or "").strip().splitlines()[0] if proc.stdout else exe
        return True, first_line[:90]
    except Exception:
        return True, exe


def check_dependencies() -> list[dict]:
    py_ok, py_ver = True, f"Python {platform.python_version()}"
    ff_ok, ff_ver = run_cmd_version(["ffmpeg", "-version"])
    node_ok, node_ver = run_cmd_version(["node", "-v"])
    return [
        {"id": "ffmpeg", "name": "FFmpeg", "installed": ff_ok, "version": ff_ver},
        {"id": "python", "name": "Python", "installed": py_ok, "version": py_ver},
        {"id": "nodejs", "name": "Node.js", "installed": node_ok, "version": node_ver},
    ]


def download_file(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "TelegramStickerConverter/1.0"})
    with urllib.request.urlopen(req, timeout=120) as resp, open(dest, "wb") as f:
        shutil.copyfileobj(resp, f)


def install_ffmpeg() -> tuple[bool, str]:
    os_name = get_os_name()
    arch = platform.machine().lower()
    try:
        if os_name == "Windows":
            if shutil.which("winget"):
                proc = subprocess.run(
                    ["winget", "install", "--id", "Gyan.FFmpeg", "-e", "--accept-source-agreements", "--accept-package-agreements"],
                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=300
                )
                if proc.returncode == 0 or shutil.which("ffmpeg"):
                    return True, "Installed via winget (restart terminal if PATH not updated)."
            # Fallback: download essentials build directly to LOCAL_BIN_DIR
            tmp_zip = Path(tempfile.gettempdir()) / "ffmpeg-release-essentials.zip"
            download_file("https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip", tmp_zip)
            with zipfile.ZipFile(tmp_zip, "r") as zf:
                for member in zf.namelist():
                    if member.endswith("/bin/ffmpeg.exe") or member.endswith("/bin/ffprobe.exe"):
                        target = LOCAL_BIN_DIR / Path(member).name
                        with zf.open(member) as src, open(target, "wb") as dst:
                            shutil.copyfileobj(src, dst)
            tmp_zip.unlink(missing_ok=True)
            return True, f"Downloaded ffmpeg.exe to {LOCAL_BIN_DIR}"

        if os_name == "macOS":
            if shutil.which("brew"):
                proc = subprocess.run(["brew", "install", "ffmpeg"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=300)
                if proc.returncode == 0:
                    return True, "Installed via Homebrew."
            # Fallback: evermeet static binary
            tmp_zip = Path(tempfile.gettempdir()) / "ffmpeg-mac.zip"
            download_file("https://evermeet.cx/ffmpeg/getrelease/zip", tmp_zip)
            with zipfile.ZipFile(tmp_zip, "r") as zf:
                zf.extractall(LOCAL_BIN_DIR)
            ffmpeg_bin = LOCAL_BIN_DIR / "ffmpeg"
            if ffmpeg_bin.exists():
                ffmpeg_bin.chmod(0o755)
            tmp_zip.unlink(missing_ok=True)
            return True, f"Downloaded ffmpeg to {LOCAL_BIN_DIR}"

        # Linux
        for mgr, args in [
            ("apt-get", ["sudo", "apt-get", "update", "&&", "sudo", "apt-get", "install", "-y", "ffmpeg"]),
            ("dnf", ["sudo", "dnf", "install", "-y", "ffmpeg"]),
            ("pacman", ["sudo", "pacman", "-S", "--noconfirm", "ffmpeg"]),
        ]:
            if shutil.which(mgr) and os.geteuid() == 0:
                cmd = ["sh", "-c", " ".join(args[1:])] if mgr == "apt-get" else args[1:]
                proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=300)
                if proc.returncode == 0:
                    return True, f"Installed via {mgr}."
        # Static build fallback (works without root!)
        arch_slug = "linuxarm64" if "arm" in arch or "aarch64" in arch else "linux64"
        url = f"https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-{arch_slug}-gpl.tar.xz"
        tmp_tar = Path(tempfile.gettempdir()) / "ffmpeg-linux.tar.xz"
        download_file(url, tmp_tar)
        with tarfile.open(tmp_tar, "r:xz") as tf:
            for member in tf.getmembers():
                if member.name.endswith("/bin/ffmpeg") or member.name.endswith("/bin/ffprobe"):
                    target = LOCAL_BIN_DIR / Path(member.name).name
                    f_src = tf.extractfile(member)
                    if f_src:
                        with open(target, "wb") as dst:
                            shutil.copyfileobj(f_src, dst)
                        target.chmod(0o755)
        tmp_tar.unlink(missing_ok=True)
        return True, f"Downloaded static ffmpeg to {LOCAL_BIN_DIR}"
    except Exception as exc:
        return False, str(exc)


def install_nodejs() -> tuple[bool, str]:
    os_name = get_os_name()
    arch = platform.machine().lower()
    node_ver = "v22.14.0"
    try:
        if os_name == "Windows":
            if shutil.which("winget"):
                proc = subprocess.run(
                    ["winget", "install", "--id", "OpenJS.NodeJS.LTS", "-e", "--accept-source-agreements", "--accept-package-agreements"],
                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=300
                )
                if proc.returncode == 0 or shutil.which("node"):
                    return True, "Installed Node.js LTS via winget."
            win_arch = "arm64" if "arm" in arch else "x64"
            tmp_zip = Path(tempfile.gettempdir()) / "node-win.zip"
            download_file(f"https://nodejs.org/dist/{node_ver}/node-{node_ver}-win-{win_arch}.zip", tmp_zip)
            node_dir = LOCAL_BIN_DIR.parent / "nodejs"
            with zipfile.ZipFile(tmp_zip, "r") as zf:
                zf.extractall(node_dir)
            extracted = next(node_dir.glob("node-*"))
            for item in extracted.iterdir():
                dest = LOCAL_BIN_DIR / item.name
                if item.is_file():
                    shutil.copy2(item, dest)
            tmp_zip.unlink(missing_ok=True)
            return True, f"Downloaded Node.js {node_ver} to {LOCAL_BIN_DIR}"

        if os_name == "macOS":
            if shutil.which("brew"):
                proc = subprocess.run(["brew", "install", "node"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=300)
                if proc.returncode == 0:
                    return True, "Installed Node.js via Homebrew."
            mac_arch = "arm64" if "arm" in arch else "x64"
            tmp_tar = Path(tempfile.gettempdir()) / "node-mac.tar.gz"
            download_file(f"https://nodejs.org/dist/{node_ver}/node-{node_ver}-darwin-{mac_arch}.tar.gz", tmp_tar)
            node_dir = LOCAL_BIN_DIR.parent / "nodejs"
            with tarfile.open(tmp_tar, "r:gz") as tf:
                tf.extractall(node_dir)
            extracted_bin = next(node_dir.glob("node-*")) / "bin"
            for item in extracted_bin.iterdir():
                shutil.copy2(item, LOCAL_BIN_DIR / item.name)
            tmp_tar.unlink(missing_ok=True)
            return True, f"Downloaded Node.js {node_ver} to {LOCAL_BIN_DIR}"

        # Linux
        lin_arch = "arm64" if "arm" in arch or "aarch64" in arch else "x64"
        tmp_tar = Path(tempfile.gettempdir()) / "node-linux.tar.xz"
        download_file(f"https://nodejs.org/dist/{node_ver}/node-{node_ver}-linux-{lin_arch}.tar.xz", tmp_tar)
        node_dir = LOCAL_BIN_DIR.parent / "nodejs"
        with tarfile.open(tmp_tar, "r:xz") as tf:
            tf.extractall(node_dir)
        extracted_bin = next(node_dir.glob("node-*")) / "bin"
        for item in extracted_bin.iterdir():
            dest = LOCAL_BIN_DIR / item.name
            shutil.copy2(item, dest)
            dest.chmod(0o755)
        tmp_tar.unlink(missing_ok=True)
        return True, f"Downloaded Node.js {node_ver} to {LOCAL_BIN_DIR}"
    except Exception as exc:
        return False, str(exc)


def convert_video(input_path: Path, output_dir: Path, mode: str) -> tuple[bool, str]:
    if not shutil.which("ffmpeg"):
        return False, "ffmpeg is not installed. Click 'Install FFmpeg' above first."

    output_dir.mkdir(parents=True, exist_ok=True)
    out_file = output_dir / f"{input_path.stem}.webm"

    if mode == "emoji":
        vf = "scale=100:100:force_original_aspect_ratio=increase:flags=lanczos,crop=100:100,fps=30"
    else:
        vf = "scale=512:512:force_original_aspect_ratio=increase:flags=lanczos,crop=512:512,fps=30"

    for br in BITRATES:
        cmd = [
            "ffmpeg", "-y", "-i", str(input_path),
            "-t", "2.99", "-an",
            "-vf", vf,
            "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p",
            "-b:v", br, "-auto-alt-ref", "0",
            str(out_file),
        ]
        proc = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
        if proc.returncode != 0:
            err_tail = (proc.stderr or "").strip().splitlines()[-1:] or ["ffmpeg error"]
            return False, err_tail[0]

        size = out_file.stat().st_size
        if size <= MAX_BYTES:
            return True, f"[OK]   {input_path.name} -> {out_file.name} ({size / 1024:.1f} KB, {br})"

    if out_file.exists():
        size = out_file.stat().st_size
        return True, f"[WARN] {input_path.name} -> {out_file.name} ({size / 1024:.1f} KB, >256 KB)"
    return False, "Conversion failed."


class StickerHandler(http.server.BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def _send_json(self, payload: dict, status: int = 200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/":
            body = HTML_PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/status":
            self._send_json({
                "os": get_os_name(),
                "arch": platform.machine(),
                "default_output_dir": str(DEFAULT_OUTPUT_DIR),
                "dependencies": check_dependencies(),
            })
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == "/api/install":
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            requested = data.get("tools", [])
            if "all" in requested:
                requested = [d["id"] for d in check_dependencies() if not d["installed"]]
            results = []
            for tool in requested:
                if tool == "ffmpeg":
                    ok, msg = install_ffmpeg()
                    results.append({"tool": "FFmpeg", "ok": ok, "message": msg})
                elif tool == "nodejs":
                    ok, msg = install_nodejs()
                    results.append({"tool": "Node.js", "ok": ok, "message": msg})
                elif tool == "python":
                    results.append({"tool": "Python", "ok": True, "message": f"Already running Python {platform.python_version()}"})
            self._send_json({"results": results})

        elif self.path == "/api/convert":
            length = int(self.headers.get("Content-Length", 0))
            content_type = self.headers.get("Content-Type", "")
            raw_body = self.rfile.read(length)
            header_bytes = f"Content-Type: {content_type}\r\nMIME-Version: 1.0\r\n\r\n".encode("utf-8")
            msg_obj = BytesParser(policy=email_default).parsebytes(header_bytes + raw_body)

            file_name = None
            file_bytes = None
            mode = "sticker"
            out_dir_str = str(DEFAULT_OUTPUT_DIR)

            for part in msg_obj.iter_parts():
                name = part.get_param("name", header="Content-Disposition")
                if name == "file":
                    file_name = part.get_filename()
                    file_bytes = part.get_payload(decode=True)
                elif name == "mode":
                    mode = part.get_content().strip()
                elif name == "output_dir":
                    out_dir_str = part.get_content().strip()

            if not file_name or file_bytes is None:
                self._send_json({"ok": False, "message": "No file uploaded."}, status=400)
                return

            out_dir = Path(out_dir_str) if out_dir_str else DEFAULT_OUTPUT_DIR
            safe_name = Path(file_name).name
            with tempfile.TemporaryDirectory() as tmpdir:
                tmp_in = Path(tmpdir) / safe_name
                tmp_in.write_bytes(file_bytes)
                ok, msg = convert_video(tmp_in, out_dir, mode)
            self._send_json({"ok": ok, "message": msg})
        else:
            self.send_error(404)


class ReusableTCPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


def main():
    port = int(os.environ.get("STICKER_UI_PORT", "0"))
    server = ReusableTCPServer(("127.0.0.1", port), StickerHandler)
    actual_port = server.server_address[1]
    url = f"http://127.0.0.1:{actual_port}/"
    print(f"Telegram Sticker Converter UI running at {url}")
    print("Press Ctrl+C to stop.")
    if "--no-browser" not in sys.argv:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.shutdown()


if __name__ == "__main__":
    main()
