# Incubadora DevOps

Proyecto integrador de los laboratorios 1–7: una API de incubadoras con PostgreSQL, frontend estático, contenedores Docker y pipeline de integración continua.

## Arquitectura

```text
Navegador -> frontend (nginx) -> api (FastAPI) -> db (PostgreSQL)
                              |
                              +-> pruebas / build / publicación en CI
```

## Ejecución local

Requisitos: Docker Desktop.

```bash
docker compose up --build
```

Abrir: `http://localhost:8080`, `http://localhost:8000/docs` y `http://localhost:8000/health`.

### Alternativa sin Docker

Si la política de la empresa no permite instalar Docker, ejecuta la API directamente con Python:

```powershell
.\run-local.ps1 -Servicio api
```

En otra ventana de PowerShell, ejecuta el frontend estático:

```powershell
.\run-local.ps1 -Servicio frontend
```

Esta modalidad permite demostrar la aplicación y la API. Docker Compose y la construcción de imágenes se validan en GitHub Actions, sin instalar Docker en el equipo local.

## Pruebas

```bash
pip install -r requirements.txt
pytest -q
```

Las pruebas usan almacenamiento en memoria para ser reproducibles en CI. La imagen Docker instala el conector PostgreSQL y en Docker Compose la API se conecta al servicio mediante `DATABASE_URL`.

## Flujo de entrega

1. Crear una rama `feature/...`.
2. Hacer un cambio pequeño y abrir un Pull Request.
3. GitHub Actions ejecuta pruebas y validaciones.
4. Al aprobar y fusionar en `main`, se construyen las imágenes.
5. La imagen se etiqueta con el SHA del commit.
6. Para rollback se vuelve a desplegar la etiqueta anterior conocida como estable.

## Evidencia para la sustentación

- Pull Request con la rama de cambio.
- Ejecución verde de `pytest`.
- `docker compose up --build` funcionando.
- `/health` y `/version` respondiendo.
- Cambio visible en el frontend.
- Registro de la imagen con etiqueta de commit.
- Explicación del rollback: seleccionar la etiqueta anterior y redeployar.

El acceso AWS del curso está bloqueado por IAM Identity Center, por lo que el despliegue cloud queda documentado como paso pendiente de credenciales del administrador. La parte local y el pipeline de CI son reproducibles sin ese acceso.
