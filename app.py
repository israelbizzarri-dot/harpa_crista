from flask import Flask, render_template, jsonify
import json, os

app = Flask(__name__)

def load_json(f):
    with open(os.path.join('data', f), encoding='utf-8') as file:
        return json.load(file)

@app.route('/')
def index(): 
    return render_template('index.html')

@app.route('/hino/<numero>')
def hino(numero):
    hinos = load_json('hinos_data.json')
    h = next((x for x in hinos if x['numero']==numero), None)
    if not h: 
        return "Hino não encontrado", 404
    return render_template('player.html', hino=h, numero=numero)

@app.route('/curiosidades')
def curiosidades(): 
    return render_template('curiosidades.html')

@app.route('/api/hymns')
def api_hymns(): 
    return jsonify(load_json('hinos_data.json'))

@app.route('/api/historia-hinos')
def api_hist(): 
    return jsonify(load_json('historia_hinos.json'))

@app.route('/api/curiosidades')
def api_cur(): 
    return jsonify(load_json('curiosidades.json'))

if __name__ == '__main__':
    print("Rotas ativas: /, /hino/<num>, /curiosidades")
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
