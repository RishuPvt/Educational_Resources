from miniflask import MiniFlask

app = MiniFlask()

@app.route("/hello", methods=["GET"])
def hello(_):
    return {"message": "Hello from MiniFlask!"}

@app.route("/login", methods=["POST"])
def login(data):
    username = data.get("username", [""])[0]
    password = data.get("password", [""])[0]

    if username == "admin" and password == "secret":
        return {"status": "success"}
    return {"status": "failure"}

app.run()