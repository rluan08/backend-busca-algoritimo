from flask import Flask, request, jsonify
from flask_cors import CORS

from BuscaNP import buscaNP
from BuscaP import buscaP

app = Flask(__name__)
CORS(app)

# =========================
# MAPA PADRÃO
# =========================

MAPA_ORIGINAL = [
    [0,0,0,0,9,0,0,0,0,0],
    [0,9,0,9,0,0,9,0,9,0],
    [0,9,0,0,0,9,0,0,0,0],
    [0,0,9,0,9,0,0,9,0,0],
    [9,0,0,0,0,0,9,0,0,9],
    [0,0,9,0,0,9,0,0,0,0],
    [0,9,0,0,9,0,0,0,9,0],
    [0,0,0,9,0,0,9,0,0,0],
    [9,0,0,0,0,9,0,0,9,0],
    [0,0,9,0,0,0,9,0,0,0],
]

# =========================
# ROTA TESTE
# =========================

@app.route("/")
def home():
    return jsonify({
        "status": "online",
        "mensagem": "API Busca de Algoritmos funcionando"
    })

# =========================
# EXECUTAR BUSCA
# =========================

@app.route("/buscar", methods=["POST"])
def buscar():

    dados = request.get_json()

    metodo = dados.get("metodo")
    inicio = dados.get("inicio")
    fim = dados.get("fim")
    mapa = dados.get("mapa")
    limite = dados.get("limite", 15)

    nx = len(mapa)
    ny = len(mapa[0])

    sol_np = buscaNP()
    sol_p = buscaP()

    caminho = None
    custo = None

    try:

        # =========================
        # BUSCAS NÃO INFORMADAS
        # =========================

        if metodo == "Amplitude":
            caminho = sol_np.amplitude_grid(inicio, fim, nx, ny, mapa)

        elif metodo == "Profundidade":
            caminho = sol_np.profundidade_grid(inicio, fim, nx, ny, mapa)

        elif metodo == "Prof. Limitada":
            caminho = sol_np.prof_limitada_grid(
                inicio,
                fim,
                nx,
                ny,
                mapa,
                limite
            )

        elif metodo == "Aprof. Iterativo":
            caminho = sol_np.aprof_iterativo_grid(
                inicio,
                fim,
                nx,
                ny,
                mapa,
                limite
            )

        elif metodo == "Bidirecional":
            caminho = sol_np.bidirecional_grid(
                inicio,
                fim,
                nx,
                ny,
                mapa
            )

        # =========================
        # BUSCAS INFORMADAS
        # =========================

        elif metodo == "Custo Uniforme":

            resultado = sol_p.custo_uniforme_grid(
                inicio,
                tuple(fim),
                mapa,
                nx,
                ny
            )

            if resultado:
                caminho, custo = resultado
                caminho.reverse()

        elif metodo == "Greedy":

            resultado = sol_p.greedy_grid(
                inicio,
                tuple(fim),
                mapa,
                nx,
                ny
            )

            if resultado:
                caminho, custo = resultado
                caminho.reverse()

        elif metodo == "A*":

            resultado = sol_p.a_estrela_grid(
                inicio,
                tuple(fim),
                mapa,
                nx,
                ny
            )

            if resultado:
                caminho, custo = resultado
                caminho.reverse()

        elif metodo == "AIA*":

            resultado = sol_p.aia_estrela_grid(
                inicio,
                tuple(fim),
                mapa,
                nx,
                ny
            )

            if resultado:
                caminho, custo = resultado
                caminho.reverse()

        # =========================
        # CUSTO PADRÃO
        # =========================

        if caminho and custo is None:
            custo = len(caminho) - 1

        # =========================
        # SUCESSO
        # =========================

        if caminho:

            caminho_convertido = []

            for p in caminho:
                caminho_convertido.append([p[0], p[1]])

            return jsonify({
                "sucesso": True,
                "caminho": caminho_convertido,
                "custo": custo,
                "passos": len(caminho_convertido) - 1
            })

        # =========================
        # FALHA
        # =========================

        return jsonify({
            "sucesso": False,
            "mensagem": "Nenhum caminho encontrado."
        })

    except Exception as e:

        return jsonify({
            "sucesso": False,
            "erro": str(e)
        })

# =========================
# EXECUTAR SERVIDOR
# =========================

if __name__ == "__main__":
    app.run(debug=True)