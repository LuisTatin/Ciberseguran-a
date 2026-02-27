from flask import Flask, request, send_file, abort
import os

app = Flask(__name__)

# ============================================================
# EXERCÍCIO 1 — Adivinhe o Código Secreto (fácil)
# ============================================================
CODIGO_SECRETO = 7  # número entre 1 e 20

@app.get('/secret')
def secret():
    code = request.args.get('code', type=int)

    if code == CODIGO_SECRETO:
        return "ACESSO CONCEDIDO! Parabéns!"
    else:
        return "Código incorreto!"


# ============================================================
# EXERCÍCIO 2 — Cofre com PIN de 4 dígitos
# ============================================================
PIN_CORRETO = "0429"

@app.get('/pin')
def pin():
    pin = request.args.get('pin', "")

    if pin == PIN_CORRETO:
        return "Cofre desbloqueado! FLAG: {FLAG-COFRE-123}"
    else:
        return "PIN incorreto."


# ============================================================
# EXERCÍCIO 3 — Descubra a Página Oculta (Directory Scan)
# ============================================================
rotas_secretas = {
    "admin": "Você achou a rota /admin!",
    "backup": "Este diretório contém arquivos antigos!",
    "dashboard": "Bem-vindo ao dashboard escondido!",
    "private": "Zona privada identificada!"
}

@app.get('/<path:rota>')
def rota_oculta(rota):
    if rota in rotas_secretas:
        return rotas_secretas[rota]
    return "404 Página não encontrada", 404


# ============================================================
# EXERCÍCIO 4 — Header Secreto
# ============================================================
@app.get('/superadmin')
def superadmin():
    header_admin = request.headers.get("X-Admin")

    if header_admin == "true":
        return "Acesso admin liberado! FLAG: {SUPER-ADMIN-999}"
    else:
        return "Acesso negado. Header incorreto."


# ============================================================
# EXERCÍCIO 5 — Download Vulnerável (Path Traversal)
# ============================================================
BASE_DIR = "files"

@app.get('/download')
def download():
    filename = request.args.get("file", "")

    # ATENÇÃO:
    # NÃO FAZER ISSO NA VIDA REAL!
    # Aqui está intencionalmente vulnerável.
    file_path = os.path.join(BASE_DIR, filename)

    if os.path.exists(file_path):
        return send_file(file_path)
    else:
        return f"Arquivo '{filename}' não encontrado."


# ============================================================
# INICIAR SERVIDOR
# ============================================================
if __name__ == "__main__":
    os.makedirs(BASE_DIR, exist_ok=True)

    # Criar arquivos de teste para o exercício 5
    with open(os.path.join(BASE_DIR, "segredo.txt"), "w") as f:
        f.write("Este é um arquivo secreto!")

    app.run(host="0.0.0.0", port=8000, debug=True)