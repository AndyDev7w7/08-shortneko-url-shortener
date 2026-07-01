# Technical Overview - ShortNeko

## Stack
Python, FastAPI, SQLite, HTML/CSS/JS

## Responsabilidades
- Entrada de datos validada antes de ejecutar operaciones principales.
- Estado de aplicacion mantenido de forma explicita.
- Respuestas de error pensadas para humanos.
- Dependencias externas evitadas salvo cuando aportan valor real.

## Ejecucion local
```bash
python -m venv .venv; pip install -r requirements.txt; uvicorn app.main:app --reload
```

## APIs y datos
Opcional: SHORTNEKO_DB para cambiar la ruta de SQLite.

## Riesgos conocidos
- Es una demo de portafolio, no un sistema productivo.
- Si usa API externa, incluye fallback o documentacion para evitar bloquear la demo.
- La seguridad de los proyectos auth/backend esta explicada como base educativa.
