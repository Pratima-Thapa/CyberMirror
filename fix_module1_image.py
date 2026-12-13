from app import create_app, db
from app.models import Module, Scenario

app = create_app()
with app.app_context():
    m = Module.query.filter_by(title="Password Security").first()
    if m:
        count = 0
        for s in Scenario.query.filter_by(module_id=m.id).all():
            s.image_filename = "password.svg"
            count += 1
        db.session.commit()
        print(f"Set password.svg on {count} scenarios for '{m.title}'.")
    else:
        print("Module not found.")
