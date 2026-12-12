import datetime
from datetime import timedelta
from flask import Blueprint, render_template, redirect, url_for, flash, request
from app import db
from app.models import User
from app.forms import LoginForm, RegisterForm
from flask_login import login_user, current_user

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    # If user is already logged in, kick them to home
    if current_user.is_authenticated:
        return redirect(url_for('home'))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        
        # 1. Check if the user exists AND if they are currently locked out
        if user and user.locked_until and user.locked_until > datetime.datetime.now():
            flash('Account temporarily locked due to too many failed attempts. Try again in 30 seconds.', 'danger')
            return render_template('auth/login.html', form=form)

        # 2. Check credentials
        if user and user.check_password(form.password.data):
            # SUCCESS: Reset the failed attempts counter!
            user.failed_attempts = 0
            user.locked_until = None
            db.session.commit()
            
            login_user(user)
            flash('Logged in successfully!', 'success')
            
            # GRC Concept: Routing based on Role (RBAC)
            if user.is_admin:
                return redirect(url_for('admin_dashboard')) # We will build this in Milestone 5
            else:
                return redirect(url_for('user_dashboard'))  # We will build this in Milestone 4
                
        else:
            # FAILURE: Increment the counter
            if user: # Only track if the user actually exists
                user.failed_attempts += 1
                # If they hit 5 attempts, lock them for 30 seconds
                if user.failed_attempts >= 5:
                    user.locked_until = datetime.datetime.now() + timedelta(seconds=30)
                db.session.commit()
            
            # Generic error message (Security best practice: don't say "Wrong password", say "Invalid credentials" so hackers can't guess emails)
            flash('Invalid email or password.', 'danger')
            
    return render_template('auth/login.html', form=form)

@auth.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('home'))

    form = RegisterForm()
    if form.validate_on_submit():
        # Check if email already exists (Username can be duplicate, email cannot)
        existing_user = User.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash('Email already registered. Please log in.', 'danger')
            return redirect(url_for('auth.login'))
        
        new_user = User(username=form.username.data, email=form.email.data)
        new_user.set_password(form.password.data)
        
        # --- ADMIN AUTO-ASSIGNMENT ---
        # If the email matches yours, make them an admin!
        if new_user.email == 'thapapratima240@gmail.com':
            new_user.is_admin = True
            
        db.session.add(new_user)
        db.session.commit()
        
        flash('Account created! Please log in.', 'success')
        return redirect(url_for('auth.login'))
        
    return render_template('auth/register.html', form=form)

@auth.route('/logout')
def logout():
    from flask_login import logout_user
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))
