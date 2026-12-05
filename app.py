from flask import Flask, render_template
from config import Config
from database.db import init_db
from routes.auth import auth_bp
from routes.resume import resume_bp
from routes.ai import ai_bp

app = Flask(__name__)
app.config.from_object(Config)
init_db()
app.register_blueprint(auth_bp)
app.register_blueprint(resume_bp)
app.register_blueprint(ai_bp)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
