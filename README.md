# Hola Mundo DevOps con Pruebas Unitarias

Aplicación web en **Python (Flask)** con pruebas unitarias en **pytest**, empaquetada con **Docker**, subida a **Docker Hub** y desplegada automáticamente en **Render** mediante **GitHub Actions**.

## Estructura del proyecto

- `app.py`: aplicación Flask con `create_app()` y la ruta principal `/`.
- `tests/test_app.py`: prueba unitaria que verifica el código de estado y la respuesta de `/`.
- `requirements.txt`: dependencias del proyecto (`flask` y `pytest`).
- `Dockerfile`: configuración para construir la imagen de la aplicación.
- `.github/workflows/ci-cd.yml`: pipeline de CI/CD que ejecuta pruebas, publica la imagen en Docker Hub y despliega en Render.

## Flujo de CI/CD

Al hacer `git push` a la rama `main`, GitHub Actions ejecuta en orden:

1. Instala las dependencias desde `requirements.txt`.
2. Ejecuta las pruebas unitarias con `python -m pytest` (si fallan, detiene el flujo).
3. Inicia sesión en Docker Hub y sube la imagen con etiquetas `:latest` y `:${{ github.sha }}`.
4. Dispara el despliegue en Render para actualizar la aplicación en producción.

## Secretos en GitHub

Configura en **Settings -> Secrets and variables -> Actions**:

- `DOCKERHUB_USERNAME`: usuario de Docker Hub (`carlosirodriguezc`).
- `DOCKERHUB_TOKEN`: token de acceso de Docker Hub.
- `RENDER_API_KEY` y `RENDER_SERVICE_ID`.