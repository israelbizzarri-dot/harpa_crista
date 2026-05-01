import os, json
from flask import Flask, render_template, jsonify, abort

app = Flask(__name__)
DATA = os.path.join(os.path.dirname(__file__), 'data')

with open(os.path.join(DATA, 'hinos_data.json'), encoding='utf-8') as f:
    raw = json.load(f)['hymns']

HINOS = {}
for v in raw.values():
    n = int(v.get('numero') or v.get('NUMERO'))
    HINOS[n] = {
        'numero': n,
        'titulo': v.get('titulo') or v.get('TITLE',''),
        'audio_mp3': v.get('audio_mp3') or v.get('AUDIO_MP3',''),
        'youtube': v.get('youtube') or v.get('YOUTUBE_URL','')
    }

@app.route('/')
def home(): return render_template('index.html')

@app.route('/hino/<int:num>')
def hino(num):
    h = HINOS.get(num)
    if not h: abort(404)
    return render_template('player.html', hino=h, numero=str(num).zfill(3))

# ESTA É A ROTA QUE ESTAVA FALTANDO
@app.route('/curiosidades')
def page_curiosidades():
    return render_template('curiosidades.html')

@app.route('/api/hymns')
def api_hymns(): return jsonify(list(HINOS.values()))

@app.route('/api/historia-hinos')
def api_hist():
    with open(os.path.join(DATA,'historia_hinos.json'), encoding='utf-8') as f: return jsonify(json.load(f))

@app.route('/api/curiosidades')
def api_cur():
    with open(os.path.join(DATA,'curiosidades.json'), encoding='utf-8') as f: return jsonify(json.load(f))

if __name__ == '__main__':
    print("Rotas ativas: /, /hino/<num>, /curiosidades")
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
 