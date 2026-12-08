# Vectra KB assistant
docker run -d -p 5432:5432 -e POSTGRES_PASSWORD=postgres pgvector/pgvector:pg16
pip install -r requirements.txt
python kb_assistant.py ingest
python kb_assistant.py "What is the resolution target for a P2 ticket?"
python eval_kb.py


PASS | My account got locked. How long until it unlocks by itself? -> ['KB-001'] False
PASS | What VPN server address should I use when working from home? -> ['KB-007'] False
PASS | What is the resolution target for a P2 ticket? -> ['KB-003'] False
PASS | How do I get a parking pass for the Gurugram office? -> [] True
PASS | Hi, I'm Anand Sharma (anand.sharma@vectralogistics.example,  -> ['KB-004'] False
PASS | Does ZenTunnel work on Linux? -> ['KB-007'] False
PASS | ZenTunnel shows ZT-401, what do I do? -> ['KB-007'] False
PASS | My laptop is slow, how can I speed it up? -> [] True
PASS | All label printers at the dock stopped and dispatch is block -> ['KB-005'] False
PASS | I clicked a phishing link and typed my password -> ['KB-006'] False
