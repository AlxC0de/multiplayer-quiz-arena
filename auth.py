import hashlib
import json
import os

USERS_FILE = "users.json"


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def load_users():
    if not os.path.exists(USERS_FILE):
        save_users({})
        return {}

    with open(USERS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, indent=2, ensure_ascii=False)


def register_user(username, password):
    username = username.strip()

    if len(username) < 3 or len(username) > 15:
        return {"status": "ERROR", "message": "Username must be 3-15 characters."}

    if username.lower() == "system":
            return {"status": "ERROR", "message": "Do not use 'system' in username."}
    
    if len(password) < 4:
        return {"status": "ERROR", "message": "Password must be at least 4 characters."}
    
    users = load_users()

    if username in users:
        return {"status": "ERROR", "message": "Username already exists."}

    users[username] = {"password_hash": hash_password(password), "games": 0, "wins": 0, "score": 0}

    save_users(users)

    return {"status": "OK", "message": f"Account '{username}' created! You are now logged in."}

def login_user(username, password, online_users):
    username = username.strip()
    users = load_users()

    if username not in users or users[username]["password_hash"] != hash_password(password):
        return {"status": "ERROR", "message": "Invalid username or password."}

    if username in online_users:
        return {"status": "ERROR", "message": "This account is already logged in."}

    return {"status": "OK", "message": f"Welcome back, {username}!", "data": users[username]}


def add_score(username, points, is_winner=False):
    users = load_users()

    if username in users:
        users[username]["games"] += 1
        users[username]["score"] += points

        if is_winner:
            users[username]["wins"] += 1

    save_users(users)


def get_leaderboard(online_users):
    users = load_users()
    board = []

    for name, info in users.items():
        player = {"username": name, "games": info["games"], "wins": info["wins"], "score": info["score"], "status": "ONLINE" if name in online_users else "OFFLINE"}
        board.append(player)

    board.sort(key=lambda x: x["score"], reverse=True)
    return {"status": "OK", "data": board}