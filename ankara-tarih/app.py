from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)

# Mekan verisi dosyası
DATA_FILE = os.path.join(os.path.dirname(__file__), 'mekanlar.json')
with open(DATA_FILE, 'r', encoding='utf-8') as f:
    MEKANLAR = json.load(f)

@app.route('/')
def index():
    return render_template('index.html', mekanlar=MEKANLAR)

@app.route('/mekan/<int:mekan_id>')
def mekan_detay(mekan_id):
    mekan = next((m for m in MEKANLAR if m['id'] == mekan_id), None)
    if not mekan:
        return "Mekan bulunamadı", 404
    return render_template('mekan.html', mekan=mekan)

@app.route('/api/mekanlar')
def api_mekanlar():
    return jsonify(MEKANLAR)

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)
