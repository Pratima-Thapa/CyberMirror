from flask import render_template, abort
from flask_login import login_required, current_user
from app import create_app, db
from app.models import Module, AssessmentResult

app = create_app()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/user-dashboard')
@login_required
def user_dashboard():
    modules = Module.query.all()
    # Pull ONLY this user's results -> {module_id: score}
    results = {r.module_id: r.score for r in
               AssessmentResult.query.filter_by(user_id=current_user.id).all()}
    completed = len(results)
    return render_template('user/user_dashboard.html',
                           modules=modules, results=results, completed=completed)

@app.route('/assessment/<int:module_id>')
@login_required
def assessment(module_id):
    module = Module.query.get_or_404(module_id)
    return render_template('user/assessment.html', module=module)

@app.route('/admin-dashboard')
@login_required
def admin_dashboard():
    if not current_user.is_admin:
        abort(403)   # backend-enforced RBAC, not just hidden links
    return render_template('admin/admin_dashboard.html')

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)
