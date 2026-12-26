"""BÚHO FL CONNECT 2.0 Community Edition. Entrada local y MCP stdio."""
import asyncio, base64, datetime, json, os, re, struct, subprocess, sys, tempfile
from pathlib import Path
from contextlib import contextmanager
import msvcrt

ROOT = Path(__file__).resolve().parent
os.environ.setdefault("FL_MCP_PORT", "BUHO_FL_CONNECT")
os.environ.setdefault("FL_MCP_DIR", str(ROOT / ".fl-mcp"))
os.environ.setdefault("FL_MCP_SERVICE", "")
os.environ.setdefault("FL_MCP_PROFILE", "full")

def navegador():
    for name in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe"):
        for var in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA"):
            if os.getenv(var):
                path = Path(os.environ[var]) / name
                if path.is_file():
                    return path
    raise RuntimeError("Instalá Chrome o Edge en Windows antes de analizar.")

@contextmanager
def exclusivo():
    folder = ROOT.parent / "Informes"
    folder.mkdir(exist_ok=True)
    with (folder / ".captura.lock").open("a+b") as lock:
        lock.seek(0)
        try:
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError:
            raise RuntimeError("Ya hay un análisis en curso.") from None
        yield folder

def exportar(path, browser):
    data = json.loads((path / "BUHO_MIX_DATA.json").read_text(encoding="utf8"))
    raw = json.dumps(data, ensure_ascii=True, allow_nan=False).replace("<", "\\u003c")
    html = (ROOT / "panel.html").read_text(encoding="utf8").replace("__DATA__", raw, 1)
    html += (ROOT / "dibujo.js").read_text(encoding="utf8")
    (path / "BUHO_MIX_REPORT.html").write_text(html, encoding="utf8")
    # Solo la copia temporal contiene la rutina de extracción.
    with tempfile.TemporaryDirectory(prefix="buho_") as tmp:
        temp = Path(tmp)
        render = temp / "render.html"
        render.write_text(html + """
<script>
let canvas = document.createElement('canvas');
function png(v){paint(canvas,v);return canvas.toDataURL('image/png').split(',')[1]}
let result = [png(false), png(true), btoa(Array.from(new TextEncoder().encode(report()),x=>String.fromCharCode(x)).join(''))];
document.body.textContent='BUHO_START'+result.join('|')+'BUHO_END'
</script>""", encoding="utf8")
        run = subprocess.run([browser, "--headless", "--no-first-run", "--no-default-browser-check",
            "--disable-background-networking", "--disable-extensions", "--disable-sync",
            "--host-resolver-rules=MAP * ~NOTFOUND", "--user-data-dir="+str(temp/"perfil"),
            "--dump-dom", render.as_uri()], capture_output=True, timeout=65,
            creationflags=subprocess.CREATE_NO_WINDOW)
        match = re.search(rb"BUHO_START([a-zA-Z0-9+/=|]+)BUHO_END", run.stdout)
        if not match or run.returncode:
            raise RuntimeError("No se pudo exportar el panel con "+browser.name)
        horizontal, vertical, text = [base64.b64decode(x, validate=True) for x in match[1].split(b"|")]
        for suffix, content, size in [("",horizontal,(1920,1080)),("_VERTICAL",vertical,(1080,1920))]:
            if content[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II",content[16:24]) != size:
                raise ValueError("PNG inválido")
            (path / ("BUHO_MIX_REPORT"+suffix+".png")).write_bytes(content)
        (path / "BUHO_DIAGNOSTICO.txt").write_text(text.decode("utf8"),encoding="utf-8-sig")
    return len(data["frames"])

def analizar(abrir):
    browser = navegador()
    with exclusivo() as folder:
        with tempfile.TemporaryDirectory(dir=folder) as tmp:
            path = Path(tmp)
            result = subprocess.run([sys.executable, "-X", "utf8", ROOT/"captura.py", path],
                                    capture_output=True, encoding="utf8", errors="replace")
            if result.returncode:
                raise RuntimeError("Captura interrumpida. Verificá FL y MIDI. "+result.stderr.strip().split("\n")[-1][:350])
            count = exportar(path, browser)
            dest = folder / datetime.datetime.now().strftime("Informe_%Y%m%d_%H%M%S_%f")
            dest.mkdir()
            for file in path.glob("BUHO_*"):
                file.replace(dest/file.name)
    dashboard = dest / "BUHO_MIX_REPORT.html"
    msg = f"30 s · {count} consultas. Informe local: {dashboard}"
    if abrir:
        try:
            os.startfile(dashboard)
        except OSError:
            msg += " (abrilo manualmente)"
    return msg

async def buho_mix_analyzer(abrir: bool = True) -> str:
    """Analiza 30 s de picos en FL Studio. Inicia el transporte si está parado y lo detiene si lo inició. Genera HTML, PNG horizontal y vertical, JSON y diagnóstico locales. No edita ni guarda el proyecto. abrir controla la apertura del HTML."""
    return await asyncio.to_thread(analizar, abrir)

def servidor():
    from fl_mcp import server
    server.mcp.add_tool(buho_mix_analyzer)
    return server

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv)>1 else "mcp"
    if mode == "mcp":
        servidor().serve()
    elif mode == "analizar":
        print(analizar(True))
    elif mode == "verificar":
        print(navegador())
        names = {t.name for t in asyncio.run(servidor().mcp.list_tools())}
        if not {"fl_status","fl_list","fl_set","fl_call","buho_mix_analyzer"} <= names:
            raise RuntimeError("Registro MCP incompleto")
        print("MCP OK:", ", ".join(sorted(names)))
    else:
        raise SystemExit("Modo desconocido")

