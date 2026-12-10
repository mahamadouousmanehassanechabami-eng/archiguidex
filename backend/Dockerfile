FROM python:3.12-slim

# Installer SWI-Prolog dans la machine
RUN apt-get update && apt-get install -y --no-install-recommends swi-prolog \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Installer les dépendances Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

# Copier le code du backend
COPY . .

# Lancer avec gunicorn (serveur de production). Render donne le port via $PORT
CMD gunicorn --bind 0.0.0.0:${PORT:-5000} --workers 1 app:app