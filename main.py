from flask import Flask, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///roles.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100))
    role = db.Column(db.String(20))  # admin yoki user

@app.route('/admin')
def admin_panel():
    user = User.query.first()

    if user.role == "admin":
        return "Welcome Admin Panel"
    return "Access Denied"

with app.app_context():
    db.create_all()

    u1 = User(username="admin1", role="admin")
    u2 = User(username="user1", role="user")

    db.session.add_all([u1, u2])
    db.session.commit()
