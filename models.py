from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'

    # User fields
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    age = db.Column(db.Integer)
    
    # For password reset functionality
    reset_token = db.Column(db.String(32))
    reset_token_expiry = db.Column(db.DateTime)

    # Timestamps for when the account was created and last updated
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, onupdate=datetime.utcnow)

    # Relationships (if applicable, for example, if user has a learning track)
    # learning_tracks = db.relationship('LearningTrack', backref='user', lazy=True)

    def __init__(self, name, email, password, age=None, goals=None, interests=None):
        self.name = name
        self.email = email
        self.password = password
        self.age = age
        self.goals = goals
        self.interests = interests

    def __repr__(self):
        return f'<User {self.name}>'

class LearningTrack(db.Model):
    __tablename__ = 'learning_tracks'

    # LearningTrack fields
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    course_name = db.Column(db.String(255), nullable=False)
    completion_status = db.Column(db.String(50), nullable=False)

    # Relationship with User
    user = db.relationship('User', backref='learning_tracks')

    def __init__(self, user_id, course_name, completion_status):
        self.user_id = user_id
        self.course_name = course_name
        self.completion_status = completion_status

    def __repr__(self):
        return f'<LearningTrack {self.course_name} for User {self.user_id}>'