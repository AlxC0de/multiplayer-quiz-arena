# Surayegin Aleksandr
import json, socket, threading, time
import auth, game, quizzes
from colors import print_green, print_red, print_blue, print_yellow


SERVER_IP = "0.0.0.0"
PORT = 5000

online_users = [] # list of online users


# prints a formatted log line to the server console
def log(tag, message):
    now = time.strftime("%H:%M:%S")
    line = f"[{now}] [{tag}] {message}"

    if tag in ("SERVER", "CONNECT"):
        print_green(line)
    elif tag == "DISCONNECT":
        print_red(line)
    elif tag in ("AUTH", "ROOM"):
        print_blue(line)
    else:
        print_yellow(line)


def route_request(request, username):
    """
    Decide which command the client sent and call the matching function
    from auth.py, quizzes.py or game.py.
    """
    action = request.get("action")

    # AUTH
    if action == "register":
        res = auth.register_user(request["username"], request["password"])
        if res["status"] == "OK":
            name = request["username"].strip()
            online_users.append(name)
            log("AUTH", f"User '{name}' registered. (Online: {len(online_users)})")
            return res, name
        return res, None

    if action == "login":
        res = auth.login_user(request["username"], request["password"], online_users)
        if res["status"] == "OK":
            name = request["username"].strip()
            online_users.append(name)
            log("AUTH", f"User '{name}' logged in. (Online: {len(online_users)})")
            return res, name
        return res, None

    if username is None:
        return {"status": "ERROR", "message": "Please login first."}, None

    if action == "logout":
        if username in online_users:
            online_users.remove(username)
        log("AUTH", f"User '{username}' logged out.")
        return {"status": "OK", "message": "Logged out."}, None

    if action == "leaderboard":
        return auth.get_leaderboard(online_users), username

    # TOPICS
    if action == "list_topics":
        return quizzes.get_all_topics(), username

    if action == "get_topic":
        return quizzes.get_topic_by_id(request["topic_id"]), username

    if action == "create_topic":
        log("CRUD", f"User '{username}' creates topic '{request['title']}'.")
        return quizzes.create_topic(username, request["title"], request["questions"]), username

    if action == "update_topic":
        log("CRUD", f"User '{username}' updates topic {request['topic_id']}.")
        return quizzes.update_topic(
            request["topic_id"], username, request["title"], request["questions"]
        ), username

    if action == "delete_topic":
        log("CRUD", f"User '{username}' deletes topic {request['topic_id']}.")
        return quizzes.delete_topic(request["topic_id"], username), username

    # ROOMS 
    if action == "list_rooms":
        return game.list_rooms(), username

    if action == "create_room":
        log("ROOM", f"User '{username}' creates a room (topic {request['topic_id']}).")
        return game.create_room(
            username, request["topic_id"], request["max_players"], request["time_limit"]
        ), username

    if action == "join_room":
        log("ROOM", f"User '{username}' joins room {request['room_id']}.")
        return game.join_room(request["room_id"], username), username

    if action == "get_room_state":
        return game.get_room_state(request["room_id"]), username

    if action == "get_question":
        return game.get_question(request["room_id"]), username

    if action == "submit_answer":
        return game.submit_answer(
            request["room_id"], username, request["q_index"], request["choice"]
        ), username

    if action == "wait_round":
        return game.wait_round(request["room_id"], request["q_index"]), username

    if action == "get_final_results":
        return game.get_final_results(request["room_id"], username), username

    return {"status": "ERROR", "message": "Unknown action."}, username


def handle_client(client_socket, address):
    """
    Handle one connected client in its own thread.
    Read requests, send replies, and clean up the user's data when they leave.
    """
    log("CONNECT", f"{address} connected.")
    username = None

    while True:
        try:
            raw = client_socket.recv(8192).decode()
            if not raw:
                break
            request = json.loads(raw)
            response, username = route_request(request, username)
            client_socket.send(json.dumps(response).encode())
        except:
            break

    # cleanup after the client has left
    if username is not None:
        if username in online_users:
            online_users.remove(username)
        game.remove_player_from_rooms(username)

    log("DISCONNECT", f"{address} (user: {username})")
    client_socket.close()


# Loads the saved data and start the TCP server.
def start_server():
    users = auth.load_users()
    topics = quizzes.load_quizzes()
    log("STORAGE", f"{len(users)} users and {len(topics)} topics are loaded.")

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((SERVER_IP, PORT))
    server_socket.listen()
    log("SERVER", f"Listening on {socket.gethostbyname(socket.gethostname())}:{PORT}")

    while True:
        client_socket, address = server_socket.accept()
        thread = threading.Thread(target=handle_client, args=(client_socket, address))
        thread.start()


start_server()