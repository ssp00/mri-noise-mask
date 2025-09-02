from flask import Flask

# create flask app
app = Flask(__name__)

@app.route("/")
def home():
    return "✅ Backend is running! MRI Noise Reduction project is alive."

if __name__ == "__main__":
    app.run(debug=True, port=5000)
