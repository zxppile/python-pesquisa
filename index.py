from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    mensagem = "🔹 Conectado ao Back-End em Python!"
    return render_template("index.html", mensagem=mensagem)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)