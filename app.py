from flask import Flask, redirect, url_for
from controllers.post_controller import post_bp
from models import post

app = Flask(__name__)
app.secret_key = "change-this-secret-key"  # needed for flash messages
app.register_blueprint(post_bp)

post    .init_db()


@app.route("/")
def home():
    return redirect(url_for("posts.index"))


if __name__ == "__main__":
    app.run(debug=True)
