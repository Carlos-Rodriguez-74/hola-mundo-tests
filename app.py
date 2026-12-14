import os
from flask import Flask


def create_app():
    app = Flask(__name__)

    @app.route("/")
    def hola_mundo():
        return "<h1>Hola Mundo | Practica Final de DevOps</h1>", 200

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)