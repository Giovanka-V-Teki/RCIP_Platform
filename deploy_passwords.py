"""Hosting: ganti password demo bawaan (nama pengguna + 123, tertulis di README) dengan DEMO_PASSWORD.

Hanya akun yang MASIH memakai password bawaan yang diganti (aman dijalankan tiap start).
Di production, DEMO_PASSWORD wajib diisi agar akun demo tidak bisa ditebak dari README.
"""
import os
import sys

from sqlalchemy import select, text

from app.platform.auth import hash_password, verify_password
from app.platform.models import AppUser
from app.shared.config import settings
from app.shared.database import SessionLocal
from seed.demo_passwords import demo_password

new = os.environ.get("DEMO_PASSWORD", "")
if not new:
    if settings.ENVIRONMENT.lower() == "production":
        sys.exit("DEMO_PASSWORD wajib diisi di production (password demo bawaan tertulis di README).")
    sys.exit(0)
if len(new) < 12:
    sys.exit("DEMO_PASSWORD minimal 12 karakter.")

db = SessionLocal()
db.execute(text("SET LOCAL rcip.seeding = 'on'"))
changed = [u for u in db.scalars(select(AppUser)).all()
           if u.hashed_password and verify_password(demo_password(u.username), u.hashed_password)]
for u in changed:
    u.hashed_password = hash_password(new)
db.commit()
print(f"password demo diganti untuk {len(changed)} akun")
