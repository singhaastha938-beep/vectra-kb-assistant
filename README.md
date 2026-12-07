# Vectra KB assistant
docker run -d -p 5432:5432 -e POSTGRES_PASSWORD=postgres pgvector/pgvector:pg16
pip install -r requirements.txt
python kb_assistant.py ingest
python kb_assistant.py "What is the resolution target for a P2 ticket?"
python eval_kb.py
