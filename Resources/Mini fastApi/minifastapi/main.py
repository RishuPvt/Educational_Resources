from minifastapi import MiniFastAPI, run
from minifastapi.database import execute_query

app = MiniFastAPI()

@app.get("/")
def home():
    return {"message": "MiniFastAPI with DB"}



@app.post("/register")
def register(body):
    username = body.get("username")
    password = body.get("password")

    execute_query(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (username, password)
    )

    return {"status": "user created"}

@app.get("/users")
def get_users():
    users = execute_query(
        "SELECT id, username FROM users",
        fetch=True
    )

    return {
        "users": [
            {"id": user[0], "username": user[1]}
            for user in users
        ]
    }

if __name__ == "__main__":
    run(app)