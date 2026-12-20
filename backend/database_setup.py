from app import app
from models import db, User, Course

with app.app_context():
    db.create_all()

    # Add a test user
    user = User(name="John Doe", preferences="Programming,AI", progress={})
    db.session.add(user)
    
    db.session.commit()
    print("Database initialized!")
