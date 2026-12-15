#!/usr/bin/env python3
"""Chequeo de seguridad estático para Nova (sin dependencias).

Uso:
    python3 security_check.py [carpeta_del_repo] [--strict]

Revisa los archivos del repo y avisa de problemas conocidos. No reemplaza una auditoría:
mira texto, no ejecuta la app. Devuelve código 1 si hay errores (o advertencias con --strict).
El estado completo frente a la lista de 20 controles está en SECURITY.md.
"""
import re
import sys
from pathlib import Path

ROOT = Path(next((a for a in sys.argv[1:] if not a.startswith("--")), ".")).resolve()
STRICT = "--strict" in sys.argv

# Hosts externos permitidos en recursos cargados (no en enlaces que abre la persona).
ALLOWED_RESOURCE_HOSTS = {"tile.openstreetmap.org"}
REQUIRED_CSP = ["default-src 'self'", "script-src 'self'", "object-src 'none'", "base-uri", "form-action"]
SECRET_PATTERNS = {
    "clave de AWS": r"AKIA[0-9A-Z]{16}",
    "clave de Google": r"AIza[0-9A-Za-z_\-]{35}",
    "clave tipo sk-": r"\bsk-[A-Za-z0-9]{20,}",
    "clave privada": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    "token en código": r"(?i)(?:api[_-]?key|secret|token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"]",
}

errors, warnings, infos = [], [], []


def read(path):
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def rel(path):
    return str(path.relative_to(ROOT))


files = [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
html = [p for p in files if p.suffix == ".html"]
code = [p for p in files if p.suffix in {".js", ".css", ".html"} and "leaflet" not in p.name]

# 1. Archivos que el README dice que existen.
readme = read(ROOT / "README.md")
for name in sorted(set(re.findall(r"`([\w.\-]+\.(?:md|yaml|py|html|js|css|kml|svg))`", readme))):
    if not (ROOT / name).exists():
        errors.append(f"README menciona `{name}` y no está en la raíz del repo.")

# 2. Política de contenido en cada página.
for p in html:
    csp = None
    for tag in re.findall(r"<meta\b[^>]*>", read(p), re.I):
        if re.search(r"Content-Security-Policy", tag, re.I):
            m = re.search(r"content=([\"'])(.*?)\1", tag, re.I | re.S)
            csp = m.group(2) if m else ""
    if csp is None:
        errors.append(f"{rel(p)}: falta la política de contenido (CSP).")
        continue
    faltan = [d for d in REQUIRED_CSP if d not in csp]
    if faltan:
        errors.append(f"{rel(p)}: la CSP no incluye {', '.join(faltan)}.")

# 3. Recursos externos y scripts en línea.
for p in html:
    txt = read(p)
    for tag, attr in (("script", "src"), ("link", "href"), ("img", "src"), ("iframe", "src")):
        for m in re.finditer(rf"<{tag}\b[^>]*\b{attr}=[\"'](https?://[^\"']+)", txt, re.I):
            host = re.sub(r"^https?://([^/]+).*", r"\1", m.group(1))
            if host not in ALLOWED_RESOURCE_HOSTS:
                errors.append(f"{rel(p)}: carga {tag} externo desde {host}.")
    for m in re.finditer(r"<script\b(?![^>]*\bsrc=)[^>]*>(.*?)</script>", txt, re.I | re.S):
        if m.group(1).strip():
            errors.append(f"{rel(p)}: script en línea (la CSP lo bloquea).")
    if re.search(r"\son(?:click|load|error|submit|change)\s*=", txt, re.I):
        errors.append(f"{rel(p)}: manejador de eventos en línea (onclick, onload...).")
    for m in re.finditer(r"<a\b[^>]*target=[\"']_blank[\"'][^>]*>", txt, re.I):
        if "noopener" not in m.group(0):
            warnings.append(f"{rel(p)}: enlace con target=_blank sin rel=noopener.")
for p in [q for q in files if q.suffix == ".css" and "leaflet" not in q.name]:
    for m in re.finditer(r"url\(\s*[\"']?(https?://[^)\"']+)", read(p)):
        warnings.append(f"{rel(p)}: CSS carga recurso externo {m.group(1)[:60]}.")

# 4. Secretos.
for p in code + [q for q in files if q.suffix in {".md", ".json", ".yaml", ".env"}]:
    txt = read(p)
    for etiqueta, pat in SECRET_PATTERNS.items():
        if re.search(pat, txt):
            errors.append(f"{rel(p)}: posible {etiqueta}.")
if not (ROOT / ".gitignore").exists():
    warnings.append("No hay .gitignore.")

# 5. Patrones peligrosos en JS propio.
for p in [q for q in code if q.suffix == ".js"]:
    txt = read(p)
    for pat, nombre in ((r"\beval\s*\(", "eval()"), (r"new Function\s*\(", "new Function()"), (r"document\.write\s*\(", "document.write()")):
        if re.search(pat, txt):
            errors.append(f"{rel(p)}: usa {nombre}.")
    n_inner = len(re.findall(r"\.innerHTML\s*=|\binnerHTML\b", txt))
    n_esc = len(re.findall(r"\$\{esc\w*\(", txt))
    if n_inner:
        infos.append(f"{rel(p)}: {n_inner} usos de innerHTML y {n_esc} llamadas a esc(). Revisar a mano que todo texto de personas pase por esc().")
    if re.search(r"password\s*:\s*\w+", txt) and "localStorage" in txt:
        warnings.append(f"{rel(p)}: la contraseña se guarda en texto plano en localStorage (SECURITY.md, control 10). Esperado en el demo, imposible en producción.")
    if p.name == "app.js" and not re.search(r"Notification|serviceWorker", txt) and re.search(r"alarm", txt):
        if re.search(r"Próximamente", txt):
            infos.append(f"{rel(p)}: las alarmas no suenan (sin Notification API ni service worker) y la pantalla las marca como próximamente.")
        else:
            warnings.append(f"{rel(p)}: hay alarmas en la interfaz y ninguna Notification API ni service worker: la pantalla promete avisos que no llegan.")

# 6. Contexto del repo.
todos = sum(read(p).count("TODO(backend") for p in code)
infos.append(f"{todos} puntos marcados TODO(backend) por reemplazar al conectar la API.")
for p in files:
    if p.suffix in {".zip", ".rar", ".7z"}:
        warnings.append(f"{rel(p)}: archivo comprimido en el repo (el material fuente puede ir fuera).")

# Resultado.
def show(title, items):
    if items:
        print(f"\n{title} ({len(items)})")
        for i in items:
            print(f"  - {i}")


print(f"Chequeo de seguridad de Nova en {ROOT}")
print(f"Páginas HTML revisadas: {len(html)}. Archivos de código revisados: {len(code)}.")
show("ERRORES", errors)
show("ADVERTENCIAS", warnings)
show("INFORMACIÓN", infos)
print("\nResultado:", "con errores" if errors else ("con advertencias" if warnings else "sin hallazgos"))
sys.exit(1 if errors or (STRICT and warnings) else 0)
