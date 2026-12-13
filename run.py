from flask import render_template, abort, request, session, redirect, url_for
from flask_login import login_required, current_user
from app import create_app, db
from app.models import User, Module, Scenario, AssessmentResult, UserAnswer
from flask import send_file
from app.pdf_generator import generate_user_report

app = create_app()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/user-dashboard')
@login_required
def user_dashboard():
    modules = Module.query.all()
    results = {r.module_id: r.score for r in
               AssessmentResult.query.filter_by(user_id=current_user.id).all()}
    completed = len(results)
    return render_template('user/user_dashboard.html',
                           modules=modules, results=results, completed=completed)

@app.route('/admin-dashboard')
@login_required
def admin_dashboard():
    if not current_user.is_admin:
        abort(403)
    stats = {
        'users': User.query.count(),
        'modules': Module.query.count(),
        'scenarios': Scenario.query.count(),
        'assessments': AssessmentResult.query.count(),
    }
    users = User.query.order_by(User.id).all()
    return render_template('admin/admin_dashboard.html', stats=stats, users=users)

# ---------- ASSESSMENT ENGINE ----------
@app.route('/assessment/<int:module_id>', methods=['GET', 'POST'])
@login_required
def assessment(module_id):
    module = Module.query.get_or_404(module_id)
    scenarios = Scenario.query.filter_by(module_id=module_id).all()
    if not scenarios:
        return "<h2>No scenarios yet.</h2><a href='/user-dashboard'>Back</a>"

    s_idx = f'm{module_id}_idx'
    s_fb = f'm{module_id}_fb'
    if s_idx not in session:
        session[s_idx] = 0
        session[s_fb] = None

    idx = session[s_idx]
    feedback = session.get(s_fb)

    # Submit an answer
    if request.method == 'POST' and idx < len(scenarios):
        scenario = scenarios[idx]
        selected = request.form.get('selected_option')
        if selected:
            is_correct = (selected == scenario.correct_option)
            db.session.add(UserAnswer(
                user_id=current_user.id, scenario_id=scenario.id,
                selected_option=selected, is_correct=is_correct))
            db.session.commit()
            msg = scenario.explanation_correct if is_correct else scenario.explanation_incorrect
            session[s_fb] = {'is_correct': is_correct, 'message': msg, 'selected': selected}
        return redirect(url_for('assessment', module_id=module_id))

    # Next question
    if request.args.get('next'):
        session[s_idx] = idx + 1
        session[s_fb] = None
        return redirect(url_for('assessment', module_id=module_id))

    # Finished -> compute + save score ONCE, then go to results
    if idx >= len(scenarios):
        if not AssessmentResult.query.filter_by(user_id=current_user.id, module_id=module_id).first():
            correct = _count_first_correct(scenarios, current_user.id)
            db.session.add(AssessmentResult(user_id=current_user.id, module_id=module_id, score=correct))
            db.session.commit()
        session.pop(s_idx, None)
        session.pop(s_fb, None)
        return redirect(url_for('assessment_results', module_id=module_id))

    scenario = scenarios[idx]
    return render_template('user/assessment.html', module=module, scenario=scenario,
                           idx=idx, total=len(scenarios), feedback=feedback)
    # --- BLOCK RETAKES ---
    existing_result = AssessmentResult.query.filter_by(user_id=current_user.id, module_id=module_id).first()
    if existing_result:
        return redirect(url_for('assessment_results', module_id=module_id))
    # --------------------- 

def _count_first_correct(scenarios, uid):
    """Count correct using the user's FIRST answer per scenario."""
    correct_count = 0
    for scenario in scenarios:
        first_answer = UserAnswer.query.filter_by(
            user_id=uid, 
            scenario_id=scenario.id
        ).order_by(UserAnswer.id).first()
        
        if first_answer and first_answer.is_correct:
            correct_count += 1
    
    return correct_count

@app.route('/assessment/<int:module_id>/results')
@login_required
def assessment_results(module_id):
    module = Module.query.get_or_404(module_id)
    scenarios = Scenario.query.filter_by(module_id=module_id).all()
    total = len(scenarios)
    result = AssessmentResult.query.filter_by(user_id=current_user.id, module_id=module_id).first()
    score = result.score if result else 0
    pct = round((score / total) * 100) if total else 0

    if pct >= 80:
        band, band_class = 'Low Risk', 'risk-low'
    elif pct >= 50:
        band, band_class = 'Medium Risk', 'risk-medium'
    else:
        band, band_class = 'High Risk', 'risk-high'

    # Build per-question review from FIRST answers
    review = []
    for s in scenarios:
        first_answer = UserAnswer.query.filter_by(
            user_id=current_user.id,
            scenario_id=s.id
        ).order_by(UserAnswer.id).first()
        
        review.append({
            's': s, 
            'a': first_answer, 
            'is_correct': first_answer.is_correct if first_answer else False
        })

    return render_template('user/results.html', module=module, score=score, total=total,
                           pct=pct, band=band, band_class=band_class, review=review)

@app.route('/wipe-progress', methods=['POST'])
@login_required
def wipe_progress():
    # Delete all their answers and results
    UserAnswer.query.filter_by(user_id=current_user.id).delete()
    AssessmentResult.query.filter_by(user_id=current_user.id).delete()
    db.session.commit()
    
    from flask import flash
    flash('All progress wiped! You can start fresh from Module 1.', 'success')
    return redirect(url_for('user_dashboard'))

@app.route('/download-report')
@login_required
def download_report():
    # Only allow download if they finished all 6 modules
    completed = AssessmentResult.query.filter_by(user_id=current_user.id).count()
    if completed < 6:
        from flask import flash
        flash("Complete all 6 modules to generate your full report.", "danger")
        return redirect(url_for('user_dashboard'))
        
    pdf_buffer = generate_user_report(current_user)
    return send_file(pdf_buffer, as_attachment=True, download_name=f'CyberMirror_Report_{current_user.username}.pdf', mimetype='application/pdf')

with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)
