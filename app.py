from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash,redirect
from models import db, Story
from formatter import format_story
from datetime import datetime
import bcrypt
from models import User

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///stories.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.secret_key = 'secret_key'

db.init_app(app)
with app.app_context():
    db.create_all()



# ---------------- LOGIN / REGISTER ----------------
@app.route("/", methods=['GET','POST'])
def login():
    if request.method == "POST":
        name = request.form['name']
        password = request.form['password']
        print("NAME:", name)
        print("PASSWORD:", password)

        user = User.query.filter_by(name=name).first()
        print("USER FOUND:", user)  # None aayega agar nahi mila
        
        if user and user.password == password:
            session['name'] = user.name
            session['email'] = user.email
            return redirect(url_for('index'))
        else: 
            return render_template("login.html", error="Invalid user")
        
    return render_template("login.html")

# ✅ SAHI  
@app.route("/write")
def index():
    if not session.get('name'):
        return redirect(url_for('login'))  # login nahi hai toh wapas login pe
    return render_template("write.html")

@app.route("/register", methods=['GET','POST'])
def register():
    if request.method == "POST":
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already registered. Please log in.", "danger")
            return redirect(url_for('login'))

        new_user = User(email=email, password=password, name=name)
        db.session.add(new_user)
        db.session.commit()
        flash("Registration successful! Please log in.", "success")
        return redirect(url_for('login'))
    return render_template("register.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('login'))

# ---------------- STORIES ----------------


@app.route("/stories")
def stories():
    all_stories = Story.query.all()
    return render_template("stories.html", stories=all_stories)

@app.route("/story/<int:id>")
def view_story(id):
    story = Story.query.get(id)
    return render_template("view_story.html", story=story)

@app.route("/delete/<int:id>", methods=["POST"])
def delete_story(id):
    story = Story.query.get_or_404(id)
    db.session.delete(story)
    db.session.commit()
    return redirect(url_for("stories"))

@app.route("/write")
def write():
    return render_template("write.html")

@app.route("/save_written", methods=["POST"])
def save_written():
    data = request.get_json()
    title = data.get("title", "Untitled")
    raw_text = data.get("content", "")

    if not raw_text.strip():
        return jsonify({"message": "Nothing to save!", "content": ""})

    formatted = format_story(raw_text)

    story = Story(title=title, content=formatted, date=datetime.now().strftime("%Y-%m-%d %H:%M"))
    db.session.add(story)
    db.session.commit()

    return jsonify({"message": "Story saved!", "content": formatted})

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True, port=5000)