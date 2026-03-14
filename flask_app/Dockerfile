# 1. Utilise une image Python légère
FROM python:3.11-slim

# 2. Définit le dossier de travail dans le container
WORKDIR /app

# 3. Copie d'abord le fichier des dépendances
# On fait ça en premier pour que Docker mette en cache l'installation des libs
COPY requirements.txt requirements.txt

# 4. Installe les dépendances (Flask, requests, etc.)
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir flask requests

# 5. Copie tout le reste du code (app_flask.py, templates/, static/)
COPY . .

# 6. Informe Docker que le container écoute sur le port 5000
EXPOSE 5000

# 7. Lance l'application Flask
# On s'assure que Flask écoute sur 0.0.0.0 pour être accessible hors du container
CMD ["python", "app.py"]