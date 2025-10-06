#app.py
from flask import Flask,render_template
from routes.mark import mark_bp
from routes.subject import subjects_bp
from routes.config import config_bp
from routes.add_sub import add_sub_bp

app = Flask(__name__)

app.register_blueprint(mark_bp)
app.register_blueprint(subjects_bp)
app.register_blueprint(config_bp)
app.register_blueprint(add_sub_bp)

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
