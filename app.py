from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "stockpredict_secret_key"

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///stockpredict.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ==========================
# User Table
# ==========================
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)


# ==========================
# Landing Page
# ==========================
@app.route('/')
@app.route('/index')
def index():
     return render_template('index.html')


# Home Page
@app.route('/home')
def home():
    return render_template('home.html')


# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(
            email=email,
            password=password
        ).first()

        if user:
            return redirect('/home')

        return "Invalid Email or Password!"

    return render_template('login.html')


# Signup Page
@app.route('/signup', methods=['GET', 'POST'])
def signup():

    if request.method == 'POST':

        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if password != confirm_password:
            return "Passwords do not match!"

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return "Email already registered!"

        new_user = User(
            name=name,
            email=email,
            password=password
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect('/login')

    return render_template('signup.html')


# Prediction Page
@app.route('/prediction')
def prediction():
    return render_template('prediction.html')


# Dashboard Page
@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


# Analytics Page
@app.route('/analytics')
def analytics():
    return render_template('analytics.html')


# Market Page
@app.route('/market')
def market():
    return render_template('market.html')


# Features Page
@app.route('/features')
def features():
    return render_template('features.html')


# About Page
@app.route('/about')
def about():
    return render_template('about.html')


# Logout Page
@app.route('/logout')
def logout():
    return render_template('logout.html')


# ==========================
# Run Application
# ==========================
if __name__ == "__main__":

    with app.app_context():
        db.create_all()
        print(db.engine.url)
        app.run(debug=True)
   