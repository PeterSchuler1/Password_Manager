from flask import Flask, render_template, request

from demo_hash_example import demo_hash_password

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("flask_template_example_v2.html")


@app.post("/save-password")
def save_password():
    password = request.form["password"]
    result = demo_hash_password(password)

    # Demo-only display so the user can see the generated hash immediately.
    # In a real application, do not display password hashes back to end users.
    return render_template(
        "flask_template_example_v2.html",
        saved_hash=result["hash"],
    )


if __name__ == "__main__":
    app.run(debug=True)
