from app import create_app, db
from app.models import Module

app = create_app()

MODULES = [
    ("Password Security", "Reuse, weak passwords, password managers, and credential exposure."),
    ("Privacy & Personal Exposure", "Oversharing, social media settings, and your digital footprint."),
    ("Phishing & Social Engineering", "Suspicious emails, fake sites, and manipulative links."),
    ("MFA & Account Security", "Multi-factor auth, account recovery, and login alerts."),
    ("Device & Software Security", "Updates, device locking, app permissions, and public Wi-Fi."),
    ("Backup & Data Protection", "Backup habits, cloud storage, recovery, and data loss."),
]

with app.app_context():
    db.create_all()
    for title, desc in MODULES:
        # Idempotent: only add if it doesn't already exist
        if not Module.query.filter_by(title=title).first():
            db.session.add(Module(title=title, description=desc))
    db.session.commit()
    print("Seeded", Module.query.count(), "modules.")
