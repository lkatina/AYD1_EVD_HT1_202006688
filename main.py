from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "nombre": "Karla Ernestina González Polanco",
        "cancion_favorita": "Forgotten, Linkin Park"
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)