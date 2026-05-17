from flask import Flask, request, jsonify
from flask_cors import CORS

from BuscaNP import buscaNP
from BuscaP import buscaP

app = Flask(__name__)
CORS(app)

busca_np = buscaNP()
busca_p = buscaP()

@app.route("/")
def home():
    return jsonify({
        "mensagem": "API Busca de Algoritmos funcionando",
        "status": "online"
    })

@app.route("/busca", methods=["POST"])
def buscar():

    dados = request.json

    metodo = dados.get("metodo")
    inicio = dados.get("inicio")
    fim = dados.get("fim")
    mapa = dados.get("mapa")
    limite = dados.get("limite", 10)

    nx = len(mapa)
    ny = len(mapa[0])

    caminho = None
    custo = None

    try:

        # BUSCAS NÃO INFORMADAS
        if metodo == "amplitude":
            caminho = busca_np.amplitude_grid(inicio, fim, nx, ny, mapa)

        elif metodo == "profundidade":
            caminho = busca_np.profundidade_grid(inicio, fim, nx, ny, mapa)

        elif metodo == "prof_limitada":
            caminho = busca_np.prof_limitada_grid(
                inicio,
                fim,
                nx,
                ny,
                mapa,
                int(limite)
            )

        elif metodo == "aprof_iterativo":
            caminho = busca_np.aprof_iterativo_grid(
                inicio,
                fim,
                nx,
                ny,
                mapa,
                int(limite)
            )

        elif metodo == "bidirecional":
            caminho = busca_np.bidirecional_grid(
                inicio,
                fim,
                nx,
                ny,
                mapa
            )

        # BUSCAS INFORMADAS
        elif metodo == "custo_uniforme":
            caminho, custo = busca_p.custo_uniforme_grid(
                inicio,
                fim,
                mapa,
                nx,
                ny
            )

        elif metodo == "greedy":
            caminho, custo = busca_p.greedy_grid(
                inicio,
                fim,
                mapa,
                nx,
                ny
            )

        elif metodo == "a_estrela":
            caminho, custo = busca_p.a_estrela_grid(
                inicio,
                fim,
                mapa,
                nx,
                ny
            )

        elif metodo == "aia_estrela":
            caminho, custo = busca_p.aia_estrela_grid(
                inicio,
                fim,
                mapa,
                nx,
                ny
            )

        if caminho:

            caminho_convertido = []

            for p in caminho:
                caminho_convertido.append(list(p))

            return jsonify({
                "success": True,
                "caminho": caminho_convertido,
                "custo": custo
            })

        else:
            return jsonify({
                "success": False,
                "mensagem": "Nenhum caminho encontrado"
            })

    except Exception as e:

        return jsonify({
            "success": False,
            "erro": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)