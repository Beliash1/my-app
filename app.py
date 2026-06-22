from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    with open("/app/data/test.txt", "w") as f:
        f.write("გამარჯობა Volume-იდან!")
    return "ფაილი შეიქმნა! ✅"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)