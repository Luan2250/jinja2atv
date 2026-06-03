from flask import Flask, jsonify, request, render_template #type: ignore
import dados

biblioteca = dados.carregar_do_arquivo() 

app = Flask(__name__)

@app.route('/')
def hello ():
    return render_template('hello.html')
    # return "Hello, World!"

@app.route("/<nome>")
def meunome(nome=None):
    return render_template('meunome.html', nome=nome)

@app.route("/name/<nome>", methods=['GET', 'POST'])
def name(nome):
    return f"Olá, eu não sou o {nome}"

@app.route('/api/biblioteca', methods=['GET' , 'POST'])
@app.route('/api/biblioteca/<isbn>', methods=['GET', 'PUT', 'DELETE'])
def manipula_livros(isbn=None):
    if request.method == 'GET':
        if isbn:
            for l in biblioteca:
                if l['isbn'] == isbn:
                    return jsonify(l)
            return jsonify("message: livro não localizado"), 404
        else:
            return render_template('biblioteca.html',biblioteca=biblioteca)
        
        
    elif request.method == 'POST':
        novo_livro = request.get_json()
        for l in biblioteca:
            if l['isbn'] == novo_livro['isbn']:
                return jsonify("Livro já está cadastrado"), 200
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return jsonify("message: livro cadastrado com sucesso"), 201
    

    elif request.method == 'DELETE':
        for l in biblioteca:
            if l['isbn'] == isbn:
                biblioteca.remove(l)
                dados.salvar_no_arquivo(biblioteca)
                return jsonify("mensagem: livro deletado com sucesso"), 200
        return jsonify("message: livro não localizado"), 404
    

    elif request.method == 'PUT':
        alteracoes = request.get_json()
        for livro in biblioteca:
            if livro['isbn'] == isbn:
                for key, value in alteracoes.items():
                    livro[key] = value
                dados.salvar_no_arquivo(biblioteca)
                return jsonify("mensagem: livro alterado com sucesso"), 200
        return jsonify("message: livro não localizado"), 404
    else:
        return 'Solicitação não aceita', 503


if __name__ == '__main__' :
    app.run(debug=True)