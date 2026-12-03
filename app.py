from flask import Flask

app = Flask(__name__)

def add(a, b):
    return a + b

@app.route("/")
def home():
    return "Hello Ruba! CI/CD Pipeline is Working!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
