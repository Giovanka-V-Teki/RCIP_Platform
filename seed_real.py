"""Hosting dengan peraturan asli: hanya akun persona + profil organisasi.

Tanpa korpus sintetis (corpus_manifest.yaml) dan tanpa data kepatuhan sintetis; korpus berasal dari
data/korpus (folder sintetis *_S_* dibuang saat build, lihat Dockerfile.deploy). Aman dijalankan tiap start.
"""
import yaml
from sqlalchemy import select, text

from app.compliance.models import OrganisationProfile
from app.platform.auth import hash_password
from app.platform.models import AppUser
from app.shared.database import SessionLocal
from seed.demo_passwords import demo_password
from seed.run import HERE, USERS

db = SessionLocal()
db.execute(text("SET LOCAL rcip.seeding = 'on'"))
for name, role in USERS:
    if not db.scalar(select(AppUser).where(AppUser.username == name)):
        db.add(AppUser(username=name, email=f"{name}@bank-sinar.example", role=role.value,
                       hashed_password=hash_password(demo_password(name))))
org = yaml.safe_load((HERE / "organisation.yaml").read_text(encoding="utf-8"))
if not db.scalar(select(OrganisationProfile).where(OrganisationProfile.organisation_name == org["organisation_name"])):
    db.add(OrganisationProfile(**org))
db.commit()
print("seed akun + profil organisasi OK")
