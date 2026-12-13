from app import create_app, db
from app.models import Module, Scenario

app = create_app()
img_map = {
    "Privacy & Personal Exposure": "privacy.svg",
    "Phishing & Social Engineering": "phishing.svg",
    "MFA & Account Security": "mfa.svg",
    "Device & Software Security": "device.svg",
    "Backup & Data Protection": "backup.svg",
}
with app.app_context():
    for title, img in img_map.items():
        m = Module.query.filter_by(title=title).first()
        if m:
            for s in Scenario.query.filter_by(module_id=m.id).all():
                s.image_filename = img
            print(f"Tagged {title} -> {img}")
    db.session.commit()
    print("Done.")
