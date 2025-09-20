from flask import Flask, render_template_string

from flask import Flask, render_template_string

from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("<h1>Welcome to Flask Docker App</h1><p>Deployed using Docker & GitHub!</p>")

@app.route("/about")
def about():
    return "This is a simple Flask app running inside Docker."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

