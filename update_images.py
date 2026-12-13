from app import create_app, db
from app.models import Scenario

app = create_app()
mapping = {
    "same password for your email": "breach.svg",
    "strongest and most secure": "lock.svg",
    "50 different online accounts": "vault.svg",
}
with app.app_context():
    for s in Scenario.query.all():
        for key, img in mapping.items():
            if key in s.scenario_text:
                s.image_filename = img
                print(f"Set {img} for scenario {s.id}")
    db.session.commit()
    print("Done.")
