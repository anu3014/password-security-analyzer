from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

from analyzer import analyze_password


app = Flask(__name__)

# Secret key for login session
app.secret_key = "my_secret_key"

# MySQL database connection
app.config["SQLALCHEMY_DATABASE_URI"] = (
    "mysql+pymysql://root:YOUR_PASSWORD@localhost/password_security_db"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# --------------------
# USER DATABASE MODEL
# --------------------

class User(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )


# --------------------
# CREATE DATABASE TABLE
# --------------------

with app.app_context():
    db.create_all()


# --------------------
# HOME PAGE
# --------------------

@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        password = request.form["password"]

        result = analyze_password(password)

    return render_template(
        "index.html",
        result=result
    )


# --------------------
# REGISTER
# --------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]

        # Check if username already exists
        user = User.query.filter_by(
            username=username
        ).first()

        if user:

            return "Username already exists!"

        # Convert password into secure hash
        hashed_password = generate_password_hash(
            password
        )

        new_user = User(
            username=username,
            password=hashed_password
        )

        db.session.add(new_user)

        db.session.commit()

        return redirect("/login")

    return render_template(
        "register.html"
    )


# --------------------
# LOGIN
# --------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]

        user = User.query.filter_by(
            username=username
        ).first()

        # Check username and password
        if user and check_password_hash(
            user.password,
            password
        ):

            session["user_id"] = user.id

            session["username"] = user.username

            return redirect("/dashboard")

        return "Invalid username or password!"

    return render_template(
        "login.html"
    )


# --------------------
# DASHBOARD
# --------------------

@app.route("/dashboard")
def dashboard():

    # Check if user is logged in
    if "user_id" not in session:

        return redirect("/login")

    return render_template(
        "dashboard.html"
    )


# --------------------
# LOGOUT
# --------------------

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# --------------------
# RUN APPLICATION
# --------------------

if __name__ == "__main__":

    app.run(
        debug=True
    )