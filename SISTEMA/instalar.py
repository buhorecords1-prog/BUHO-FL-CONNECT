from pathlib import Path
import datetime, json, os, shutil, subprocess, sys, hashlib, tomllib
root = Path(__file__).resolve().parent.parent
sysdir = root/"SISTEMA"
dep = sysdir/"DEPENDENCIAS"
if sys.version_info[:2] != (3,12) or sys.maxsize < 2**32:
    raise SystemExit("Se necesita Python 3.12 x64.")
for row in (dep/"SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
    digest, name = row.split(" *")
    if hashlib.sha256((dep/name).read_bytes()).hexdigest()!=digest:
        raise SystemExit("Dependencia alterada: "+name)
env = sysdir/".venv"
py = env/"Scripts/python.exe"
if not py.exists():
    subprocess.check_call([sys.executable,"-m","venv",env])
subprocess.check_call([py,"-m","pip","--isolated","install","--disable-pip-version-check","--no-index",
                       "--find-links",dep/"wheels","fl-mcp==0.6.0"])
subprocess.check_call([py,sysdir/"buho.py","verificar"])
docs = subprocess.check_output(["powershell.exe","-NoProfile","-Command",
    "[Console]::OutputEncoding=[Text.Encoding]::UTF8;[Environment]::GetFolderPath('MyDocuments')"],encoding="utf-8-sig").strip()
if not Path(docs).is_absolute():
    raise SystemExit("No se encontró Documentos.")
hw = Path(docs)/"Image-Line/FL Studio/Settings/Hardware/BUHO_FL_CONNECT"
def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes()==data:
            return
        if input("Existe una versión distinta de "+str(path)+". ¿Respaldar y reemplazar? [s/N] ").lower()!="s":
            raise SystemExit("Se conservó el archivo. Instalación incompleta.")
        shutil.copy2(path,path.with_suffix(".bak."+datetime.datetime.now().strftime("%Y%m%d%H%M%S%f")))
    path.write_bytes(data)
put(hw/"device_FLMCP.py",(dep/"controlador/BUHO_FL_CONNECT/device_FLMCP.py").read_bytes())
config=(sysdir/"config/config.toml.template").read_text(encoding="utf8")
for k,v in dict(PY=py,APP=sysdir/"buho.py",BOX=hw,DATA=sysdir/".fl-mcp").items():
    config=config.replace("__"+k+"__",json.dumps(str(v),ensure_ascii=False))
tomllib.loads(config)
put(root/".codex/config.toml", config.encode("utf8"))
(sysdir/".fl-mcp").mkdir(exist_ok=True)
print("Instalación finalizada. Configurá MIDI según README.md.")

