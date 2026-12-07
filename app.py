import os, io, json, shutil, zipfile, tempfile, subprocess
from pathlib import Path
from flask import Flask, request, jsonify, send_file, render_template_string

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024
ROOT = Path("/app")
HTML = """<!doctype html><html lang="pt-br"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Realista 3D — teste</title><style>body{font:16px system-ui;max-width:720px;margin:40px auto;padding:0 18px;background:#10151e;color:#eef2f8}main{background:#1b2432;padding:24px;border-radius:16px}input,button{display:block;margin:14px 0;padding:12px;width:100%;box-sizing:border-box}button{background:#74a7ff;border:0;border-radius:8px;font-weight:700}small{color:#b6c2d4}</style><main><h1>Realista 3D em Código</h1><p>Teste de dependências OpenGL/EGL por software.</p><p>Envie o ZIP original da skill <b>realista-3d-codigo-plugin.zip</b>. O servidor tentará renderizar um único frame de baixa resolução da cena orbital.</p><form action="/render-test" method="post" enctype="multipart/form-data"><input type="file" name="bundle" accept=".zip" required><button>Testar renderização</button></form><small>Plano gratuito: serviço pode demorar para acordar e os arquivos temporários são apagados quando o serviço reinicia ou hiberna. Não envie arquivos privados.</small></main></html>"""

@app.get("/")
def home():
    return render_template_string(HTML)

@app.get("/health")
def health():
    return jsonify(status="ok", renderer="awaiting-skill-zip")

@app.post("/render-test")
def render_test():
    uploaded = request.files.get("bundle")
    if not uploaded or not uploaded.filename.lower().endswith(".zip"):
        return jsonify(error="Envie o ZIP original da skill."), 400
    with tempfile.TemporaryDirectory(prefix="realista3d-") as td:
        work = Path(td)
        archive = work / "skill.zip"
        uploaded.save(archive)
        try:
            with zipfile.ZipFile(archive) as z:
                for info in z.infolist():
                    target = (work / info.filename).resolve()
                    if work.resolve() not in target.parents and target != work.resolve():
                        return jsonify(error="ZIP contém caminho inválido."), 400
                z.extractall(work)
        except zipfile.BadZipFile:
            return jsonify(error="O arquivo enviado não é um ZIP válido."), 400

        matches = list(work.rglob("render.py"))
        if not matches:
            return jsonify(error="Não encontrei scripts/render.py dentro do ZIP."), 400
        script = matches[0]
        script_dir = script.parent
        scene = ROOT / "cenas" / "01_ameaca_orbital.json"
        out = work / "render-out"
        env = os.environ.copy()
        env.update({"LIBGL_ALWAYS_SOFTWARE":"1","EGL_PLATFORM":"surfaceless","MESA_LOADER_DRIVER_OVERRIDE":"llvmpipe"})
        cmd = ["python", str(script), str(scene), "--out", str(out), "--quality", "rascunho", "--res", "320x568", "--still", "2.0"]
        try:
            result = subprocess.run(cmd, cwd=script_dir, env=env, capture_output=True, text=True, timeout=210)
        except subprocess.TimeoutExpired:
            return jsonify(error="O teste excedeu 210 segundos no plano gratuito. Isso não confirma falha do EGL; o limite de CPU pode ser insuficiente."), 504
        image = out / "still.png"
        if result.returncode != 0 or not image.exists():
            return jsonify(error="A renderização falhou.", exit_code=result.returncode, stdout=result.stdout[-3000:], stderr=result.stderr[-5000:]), 500
        data = image.read_bytes()
        return send_file(io.BytesIO(data), mimetype="image/png", as_attachment=True, download_name="teste-realista3d.png")

@app.errorhandler(413)
def too_large(_):
    return jsonify(error="ZIP muito grande. Limite: 25 MB."), 413
