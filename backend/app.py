from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import db, User
from datetime import datetime, timedelta
from flask_mail import Mail, Message
from werkzeug.security import generate_password_hash, check_password_hash
import re
import logging
import secrets
import random
import string
import os
import bcrypt

# Initialize the Flask app
app = Flask(__name__)
app.config.from_object('config.Config')  # Ensure this points to your configuration file/module
db.init_app(app)
app.logger.setLevel(logging.DEBUG)

# Ensure database tables are created before handling requests
@app.before_request
def create_tables():
    try:
        db.create_all()
    except Exception as e:
        print(f"Error creating tables: {e}")
        flash("An error occurred while setting up the database.", "error")

@app.route('/')
def dashboard():
    return render_template('dashboard.html')  # Render the dashboard page

@app.route('/index')
def index():
    return render_template('index.html')  # Render the index page

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['username']
        password = request.form['password']

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            flash('Login successful!', 'success')
            session['user_id'] = user.id
            session['username'] = user.name  # Store username in session
            return redirect(url_for('index'))  # Redirect to dashboard after successful login
        else:
            flash('Invalid email or password.', 'error')
            return redirect(url_for('login'))

    return render_template('login.html')

@app.route('/logout', methods=['GET', 'POST'])
def logout():
    # Only flash on logout errors or specific logout actions if necessary
    if 'user_id' in session:
        session.pop('user_id', None)
        session.pop('username', None)
        flash('You have been logged out successfully.', 'success')
    return redirect(url_for('dashboard'))

@app.route('/learning-track')
def learning_track():
    if 'user_id' not in session:
        flash('You need to be logged in to access the learning track.', 'error')
        return redirect(url_for('login'))
    return render_template('learning_track.html')

@app.route('/eResources')
def eResources():
    if 'user_id' not in session:
        flash('You need to be logged in to access the eResources.', 'error')
        return redirect(url_for('login'))
    return render_template('eResources.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        dob = request.form['dob']
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            flash('Invalid email format!', 'error')
            return redirect(url_for('register'))

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash('Email already exists. Please use a different email.', 'error')
            return redirect(url_for('register'))

        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return redirect(url_for('register'))

        try:
            birth_date = datetime.strptime(dob, '%Y-%m-%d')
        except ValueError:
            flash("Invalid date format. Please use YYYY-MM-DD.", 'error')
            return redirect(url_for('register'))

        today = datetime.today()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')

        try:
            new_user = User(name=name, email=email, age=age, password=hashed_password)
            db.session.add(new_user)
            db.session.commit()

            flash('Registration successful! Please log in to continue.', 'success')
            return redirect(url_for('login'))
        except Exception as e:
            flash(f"Error during registration: {str(e)}", 'error')
            return redirect(url_for('register'))

    return render_template('register.html')

@app.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form.get('email').strip()
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')

        app.logger.debug(f"Received email: {email}")  # Log the email received

        if new_password != confirm_password:
            flash('Passwords do not match. Please try again.', 'error')
            return redirect(url_for('forgot_password'))

        user = User.query.filter_by(email=email).first()
        app.logger.debug(f"User found: {user}")  # Log the user object or None

        if user:
            hashed_password = generate_password_hash(new_password, method='pbkdf2:sha256')
            user.password = hashed_password
            db.session.commit()

            flash('Password updated successfully!', 'success')
            return redirect(url_for('login'))
        else:
            flash('No user found with that email address.', 'error')

    return render_template('forgot_password.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)  # Set debug=False in production
