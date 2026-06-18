from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Server is working"

@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        return request.args.get("hub.challenge")

    if request.method == "POST":
        data = request.json
        print("New Message:", data)
        return "OK"

if __name__ == "__main__":
    app.run(port=5000)