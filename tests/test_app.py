from app import create_app


def test_hola_mundo_ruta_principal():
    app = create_app()
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Hola Mundo | Practica Final de DevOps" in response.data