FROM python:3.11-slim

WORKDIR /api

COPY api/requirements.txt requirements.txt
RUN pip install -r requirements.txt

# À l'intérieur de api/Dockerfile

# Copier le fichier qui est à la racine du contexte (.)
COPY pyproject.toml .

# Copier le contenu du dossier api dans le conteneur
COPY . .
RUN pip install .

# Bad Practice mais on ne peut pas faire autrement pour le moment.
#COPY models/pipeline.pkl models/pipeline.pkl


COPY . .

ENV MODEL_FOLDER="models"

CMD fastapi run api/main.py --host 0.0.0.0 --port $PORT