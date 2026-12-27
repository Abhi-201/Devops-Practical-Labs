
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>My Dockerized Task Manager</h1>
    <p>My first DevOps portfolio project!</p>
    <p>Application is running successfully inside Docker.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
