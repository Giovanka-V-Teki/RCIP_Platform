set -e
# ponytail: Redis + worker di container yang sama; pisahkan bila pindah ke hosting berbayar
redis-server --daemonize yes --save "" --appendonly no --dir /tmp
alembic upgrade head
python seed_real.py  # akun + profil organisasi saja; korpus = peraturan asli dari data/korpus
python deploy_passwords.py  # password demo bawaan diganti DEMO_PASSWORD (wajib di production)
celery -A app.worker.celery_app worker --beat --schedule /tmp/celerybeat-schedule --loglevel=info --concurrency=1 &
exec uvicorn serve:app --host 0.0.0.0 --port "${PORT:-7860}"
