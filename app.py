import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, abort, Request
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
# Basic string for session securing
app.config['SECRET_KEY'] = 'a-super-secret-key-for-development-only'
# Use SQLite for database, file will be created in an 'instance' folder by default
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# Allow up to 16MB payloads (critical for Base64 embedded images in notes)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
# Set individual form field memory limit to 16MB (crucial for URL-encoded Base64 forms)
Request.max_form_memory_size = 16 * 1024 * 1024



db = SQLAlchemy(app)
login_manager = LoginManager(app)
# Telling Flask-Login which view handles login 
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

# --- Models ---
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    # The hashed password will be stored here for security
    password_hash = db.Column(db.String(150), nullable=False)
    
    # Relationship to Note: One user can have many notes
    # 'author' backref allows us to access the user from a note object like 'note.author'
    notes = db.relationship('Note', backref='author', lazy=True)

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Foreign key restricts note visibility and modifications to the note's creator
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

# --- Login Manager logic ---
@login_manager.user_loader
def load_user(user_id):
    # This function is used by Flask-Login to load the user for the current session
    return User.query.get(int(user_id))

# --- Routes ---

@app.route('/')
def index():
    # If the user is authenticated, skip the landing page and go to dashboard
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Check if username already exists in database
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            flash('Username already exists. Please pick a different one.', 'danger')
            return redirect(url_for('register'))
            
        # Hash the password safely using scrypt
        hashed_password = generate_password_hash(password, method='scrypt')
        new_user = User(username=username, password_hash=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration successful! You can now log in.', 'success')
        return redirect(url_for('login'))
        
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Look up the user by username
        user = User.query.filter_by(username=username).first()
        # Ensure user exists and the password entered matches the stored hash
        if user and check_password_hash(user.password_hash, password):
            login_user(user, remember=True)
            flash('Logged in successfully.', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Login unsuccessful. Please check your username and password.', 'danger')
            
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    # End the user session
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    # Fetch Notes specifically for the currently logged in user
    notes = Note.query.filter_by(user_id=current_user.id).order_by(Note.date_created.desc()).all()
    return render_template('dashboard.html', notes=notes)

@app.route('/note/new', methods=['GET', 'POST'])
@login_required
def new_note():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        
        # Bind the new note to the current_user so it's only visible to them
        note = Note(title=title, content=content, author=current_user)
        db.session.add(note)
        db.session.commit()
        
        flash('Note created successfully!', 'success')
        return redirect(url_for('dashboard'))
        
    return render_template('edit.html', note=None)

@app.route('/note/<int:note_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_note(note_id):
    # If a note with this id doesn't exist, will throw a 404 cleanly
    note = Note.query.get_or_404(note_id)
    
    # Security check: Ensure the currently logged-in user is actually the note author
    if note.author != current_user:
        abort(403) # 403 Forbidden is used for unpermitted access
        
    if request.method == 'POST':
        note.title = request.form.get('title')
        note.content = request.form.get('content')
        db.session.commit()
        
        flash('Note updated successfully!', 'success')
        return redirect(url_for('dashboard'))
        
    return render_template('edit.html', note=note)

@app.route('/note/<int:note_id>/delete', methods=['POST'])
@login_required
def delete_note(note_id):
    note = Note.query.get_or_404(note_id)
    
    # Security check: only the author can delete their note
    if note.author != current_user:
        abort(403)
        
    db.session.delete(note)
    db.session.commit()
    flash('Note deleted.', 'info')
    return redirect(url_for('dashboard'))

def configure_database():
    with app.app_context():
        # Auto-create tables securely before start if they are missing
        db.create_all()

if __name__ == '__main__':
    configure_database()
    app.run(debug=True, port=5000)
