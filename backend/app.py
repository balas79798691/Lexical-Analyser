from flask import Flask, request, jsonify
from flask_cors import CORS
from lexical_analyzer import tokenize

app = Flask(__name__)
CORS(app)

@app.get('/api/health')
def health():
    return jsonify({'status': 'ok'})

@app.post('/api/analyze')
def analyze():
    data = request.get_json(silent=True) or {}
    source = data.get('code', '')
    if not isinstance(source, str):
        return jsonify({'error': 'code must be a string'}), 400
    tokens = tokenize(source)
    return jsonify({'tokens': [{'type': t, 'lexeme': l} for t, l in tokens]})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
