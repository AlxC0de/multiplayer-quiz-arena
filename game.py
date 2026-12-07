# Toirov Asilbek
import time
import auth
import quizzes

MIN_PLAYERS = 1
MAX_PLAYERS = 6
MIN_TIME_LIMIT = 5
MAX_TIME_LIMIT = 60

rooms = {}
next_room_id = 101


# Returns all rooms that are currently waiting for players
def list_rooms():
    available = []
    for room_id, room in rooms.items():
        if room["status"] == "WAITING":
            available.append({
                "room_id": room_id,
                "topic_id": room["topic_id"],
                "topic_title": room["topic_title"],
                "author": room["author"],
                "players": len(room["players"]),
                "max_players": room["max_players"],
                "time_limit": room["time_limit"],
                "status": room["status"]
            })
    return {"status": "OK", "data": available}


# Creates a new solo (1 player) or multiplayer (2-6 players) room
def create_room(username, topic_id, max_players, time_limit):
    global next_room_id

    try:
        topic_id = int(topic_id)
        max_players = int(max_players)
        time_limit = int(time_limit)
    except (ValueError, TypeError):
        return {"status": "ERROR", "message": "Topic ID, players and time limit must be numbers."}

    if max_players < MIN_PLAYERS or max_players > MAX_PLAYERS:
        return {"status": "ERROR", "message": f"Players must be between {MIN_PLAYERS} and {MAX_PLAYERS}."}

    if time_limit < MIN_TIME_LIMIT or time_limit > MAX_TIME_LIMIT:
        return {"status": "ERROR", "message": f"Time limit must be between {MIN_TIME_LIMIT} and {MAX_TIME_LIMIT} seconds."}

    topic_res = quizzes.get_topic_by_id(topic_id)
    if topic_res.get("status") != "OK":
        return topic_res

    topic = topic_res["data"]
    if not topic.get("questions"):
        return {"status": "ERROR", "message": "Selected topic has no questions."}

    # Copy questions so editing the topic later does not affect this match
    questions_copy = []
    for q in topic["questions"]:
        questions_copy.append({
            "text": q["text"],
            "options": list(q["options"]),
            "answer": q["answer"]
        })

    # Solo room starts immediately; multiplayer room waits in lobby
    status = "PLAYING" if max_players == 1 else "WAITING"

    room_id = next_room_id
    next_room_id += 1

    rooms[room_id] = {
        "room_id": room_id,
        "host": username,
        "topic_id": topic["id"],
        "topic_title": topic["title"],
        "author": topic["author"],
        "questions": questions_copy,
        "max_players": max_players,
        "time_limit": time_limit,
        "status": status,
        "players": [username],
        "scores": {username: 0},
        "current_q": 0,
        "round_starts": {},
        "answers": {},
        "round_finished": {},
        "stats_updated": False
    }

    return {
        "status": "OK",
        "message": f"Room #{room_id} created!",
        "data": {
            "room_id": room_id,
            "status": status,
            "players": 1,
            "max_players": max_players,
            "time_limit": time_limit,
            "total_questions": len(questions_copy)
        }
    }


# Adds a player to an existing WAITING room
def join_room(room_id, username):
    try:
        room_id = int(room_id)
    except (ValueError, TypeError):
        return {"status": "ERROR", "message": "Invalid Room ID."}

    if room_id not in rooms:
        return {"status": "ERROR", "message": "Room not found."}

    room = rooms[room_id]

    if room["status"] != "WAITING":
        return {"status": "ERROR", "message": "Room is already playing or finished."}

    if username in room["players"]:
        return {"status": "ERROR", "message": "You are already in this room."}

    if len(room["players"]) >= room["max_players"]:
        return {"status": "ERROR", "message": "Room is full."}

    room["players"].append(username)
    room["scores"][username] = 0

    # Start game once all required players join
    if len(room["players"]) == room["max_players"]:
        room["status"] = "PLAYING"

    return {
        "status": "OK",
        "message": f"Joined Room #{room_id}!",
        "data": {
            "room_id": room_id,
            "status": room["status"],
            "players": len(room["players"]),
            "max_players": room["max_players"],
            "time_limit": room["time_limit"],
            "total_questions": len(room["questions"])
        }
    }


# Returns current lobby/game state of a room
def get_room_state(room_id):
    try:
        room_id = int(room_id)
    except (ValueError, TypeError):
        return {"status": "ERROR", "message": "Invalid Room ID."}

    if room_id not in rooms:
        return {"status": "ERROR", "message": "Room not found."}

    room = rooms[room_id]
    return {
        "status": "OK",
        "data": {
            "room_id": room_id,
            "status": room["status"],
            "players": list(room["players"]),
            "player_count": len(room["players"]),
            "max_players": room["max_players"],
            "time_limit": room["time_limit"],
            "current_q": room["current_q"],
            "total_questions": len(room["questions"])
        }
    }


# Sends the current question to players and records round start time
def get_question(room_id):
    try:
        room_id = int(room_id)
    except (ValueError, TypeError):
        return {"status": "ERROR", "message": "Invalid Room ID."}

    if room_id not in rooms:
        return {"status": "ERROR", "message": "Room not found."}

    room = rooms[room_id]
    q_index = room["current_q"]
    total_q = len(room["questions"])

    if q_index >= total_q:
        room["status"] = "FINISHED"
        return {"status": "OK", "data": {"game_over": True}}

    # Save round start timestamp when the first player requests the question
    if q_index not in room["round_starts"]:
        room["round_starts"][q_index] = time.time()
        room["answers"][q_index] = {}
        room["round_finished"][q_index] = False

    q = room["questions"][q_index]
    return {
        "status": "OK",
        "data": {
            "game_over": False,
            "room_id": room_id,
            "q_index": q_index,
            "question_num": q_index + 1,
            "total_questions": total_q,
            "text": q["text"],
            "options": q["options"],
            "time_limit": room["time_limit"]
        }
    }


# Checks player answer, measures time, and adds speed bonus points
def submit_answer(room_id, username, q_index, choice):
    try:
        room_id = int(room_id)
        q_index = int(q_index)
    except (ValueError, TypeError):
        return {"status": "ERROR", "message": "Invalid room or question number."}

    if room_id not in rooms:
        return {"status": "ERROR", "message": "Room not found."}

    room = rooms[room_id]

    if username not in room["players"]:
        return {"status": "ERROR", "message": "You are not in this room."}

    if q_index < 0 or q_index >= len(room["questions"]):
        return {"status": "ERROR", "message": "Invalid question index."}

    if q_index not in room["round_starts"]:
        return {"status": "ERROR", "message": "Round has not started yet."}

    if username in room["answers"][q_index]:
        existing = room["answers"][q_index][username]
        if existing["status"] == "TIMEOUT":
            return {
                "status": "OK",
                "message": "Time is up! Your answer was too late.",
                "data": {
                    "choice": existing["choice"],
                    "elapsed": existing["time"],
                    "points": 0,
                    "status": "TIMEOUT"
                }
            }
        return {"status": "ERROR", "message": "You already answered this question."}

    choice = str(choice).strip().upper()
    if choice not in ["A", "B", "C", "D"]:
        return {"status": "ERROR", "message": "Choice must be A, B, C, or D."}

    elapsed = round(time.time() - room["round_starts"][q_index], 1)
    time_limit = room["time_limit"]
    correct = room["questions"][q_index]["answer"].strip().upper()

    # 10 base points + 1 point for each full remaining second
    if elapsed > time_limit:
        points = 0
        ans_status = "TIMEOUT"
    elif choice == correct:
        bonus = max(0, int(time_limit - elapsed))
        points = 10 + bonus
        ans_status = "CORRECT"
    else:
        points = 0
        ans_status = "WRONG"

    room["answers"][q_index][username] = {
        "choice": choice,
        "time": elapsed,
        "points": points,
        "status": ans_status
    }
    room["scores"][username] = room["scores"].get(username, 0) + points

    return {
        "status": "OK",
        "message": f"Answer '{choice}' sent in {elapsed}s!",
        "data": {
            "choice": choice,
            "elapsed": elapsed,
            "points": points,
            "status": ans_status
        }
    }


# Ends the round when all active players answer or when time_limit expires
def wait_round(room_id, q_index):
    try:
        room_id = int(room_id)
        q_index = int(q_index)
    except (ValueError, TypeError):
        return {"status": "ERROR", "message": "Invalid room or question number."}

    if room_id not in rooms:
        return {"status": "ERROR", "message": "Room not found."}

    room = rooms[room_id]

    if q_index not in room["round_starts"]:
        return {"status": "ERROR", "message": "Round not found."}

    elapsed = time.time() - room["round_starts"][q_index]
    time_limit = room["time_limit"]

    # Check if every active player in the room has submitted an answer
    all_answered = True
    for player in room["players"]:
        if player not in room["answers"][q_index]:
            all_answered = False
            break

    # Finalize the round if all answered or time ran out
    if not room["round_finished"].get(q_index, False):
        if all_answered or elapsed >= time_limit:
            for player in room["players"]:
                if player not in room["answers"][q_index]:
                    room["answers"][q_index][player] = {
                        "choice": "-",
                        "time": float(time_limit),
                        "points": 0,
                        "status": "TIMEOUT"
                    }

            room["round_finished"][q_index] = True
            room["current_q"] = q_index + 1

            if room["current_q"] >= len(room["questions"]):
                room["status"] = "FINISHED"

    if not room["round_finished"].get(q_index, False):
        return {"status": "OK", "data": {"round_finished": False}}

    correct = room["questions"][q_index]["answer"].strip().upper()
    results = []
    for player in room["players"]:
        ans = room["answers"][q_index].get(player, {
            "choice": "-",
            "time": float(time_limit),
            "points": 0,
            "status": "TIMEOUT"
        })
        results.append({
            "username": player,
            "choice": ans["choice"],
            "time": ans["time"],
            "points": ans["points"],
            "status": ans["status"],
            "total_score": room["scores"].get(player, 0)
        })

    return {
        "status": "OK",
        "data": {
            "round_finished": True,
            "correct_answer": correct,
            "results": results,
            "game_over": room["status"] == "FINISHED"
        }
    }


# Builds final match standings and updates user stats in users.json once
def get_final_results(room_id, username):
    try:
        room_id = int(room_id)
    except (ValueError, TypeError):
        return {"status": "ERROR", "message": "Invalid Room ID."}

    if room_id not in rooms:
        return {"status": "ERROR", "message": "Room not found."}

    room = rooms[room_id]

    standings = []
    for player in room["players"]:
        standings.append({
            "username": player,
            "score": room["scores"].get(player, 0),
            "winner": False
        })

    standings.sort(key=lambda item: item["score"], reverse=True)

    # Award win only in multiplayer rooms if top score is greater than 0
    if standings and room["max_players"] > 1 and standings[0]["score"] > 0:
        top_score = standings[0]["score"]
        for entry in standings:
            if entry["score"] == top_score:
                entry["winner"] = True

    # Save scores and wins to users.json only once per room
    if not room["stats_updated"]:
        room["stats_updated"] = True
        for entry in standings:
            auth.add_score(entry["username"], entry["score"], entry["winner"])

    return {
        "status": "OK",
        "data": {
            "room_id": room_id,
            "is_multiplayer": room["max_players"] > 1,
            "standings": standings
        }
    }


# Removes a disconnected player from all rooms so the match does not freeze
def remove_player_from_rooms(username):
    for room_id in list(rooms.keys()):
        if username in rooms[room_id]["players"]:
            rooms[room_id]["players"].remove(username)
            if len(rooms[room_id]["players"]) == 0:
                del rooms[room_id]
