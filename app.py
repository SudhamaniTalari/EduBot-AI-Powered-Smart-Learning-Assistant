from flask import Flask, render_template,request,redirect,url_for
from config import DATABASE_URL, SECRET_KEY
from routes import chat, quiz, performance

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY

# Register Blueprints
app.register_blueprint(chat.chat_bp, url_prefix="/chat")
app.register_blueprint(quiz.quiz_bp, url_prefix="/quiz")
app.register_blueprint(performance.performance_bp, url_prefix="/performance")

# Home route
@app.route("/")
def home():
    return render_template("home.html")

# Student dashboard route
@app.route("/student")
def student_dashboard():
    return render_template("student_dashboard.html")

# Teacher dashboard route
@app.route("/teacher")
def teacher_dashboard():
    return render_template("teacher_dashboard.html")


if __name__ == "__main__":
    print("Database URL in Flask:", DATABASE_URL)
    app.run(debug=True)
