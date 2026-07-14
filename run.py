from flask import Flask
from config import DATABASE_URL, SECRET_KEY
from routes import chat, quiz, performance

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY

# Register Blueprints
app.register_blueprint(chat.chat_bp, url_prefix="/chat")
app.register_blueprint(quiz.quiz_bp, url_prefix="/quiz")
app.register_blueprint(performance.performance_bp, url_prefix="/performance")

print("Database URL in Flask:", DATABASE_URL)

if __name__ == "__main__":
    app.run(debug=True)
