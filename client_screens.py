#O'lmasov Mirjalol
import time
from colors import print_green, print_red, print_blue, print_yellow


def view_topics_screen(sock, username, send_request, input_int):
    """
    Get all topics from the server and show them in a table.
    Let the user pick a topic ID to see its questions and answers.
    """
    res = send_request(sock, {"action": "list_topics"})

    if res["status"] != "OK":
        print_red(f"[!] Server Error: {res['message']}")
        return

    print_blue("\n========== ALL TOPICS ==========")
    print_yellow(f"{'ID':<5} {'Topic Title':<25} {'Questions':<12} {'Author'}")
    print("-" * 60)

    for topic in res["data"]:
        author = topic["author"]
        if author == username:
            author += " (You)"
        print(f"{topic['id']:<5} {topic['title']:<25} {topic['count']:<12} {author}")

    tid = input_int("Enter Topic ID to inspect (0 to back): ", 0)
    if tid == 0:
        return

    res = send_request(sock, {"action": "get_topic", "topic_id": tid})

    if res["status"] != "OK":
        print_red(f"[!] Server Error: {res['message']}")
        return

    topic = res["data"]
    print_blue(f"\n--- {topic['title']} (by {topic['author']}) ---")

    for i, question in enumerate(topic["questions"], 1):
        print(f"\n{i}. {question['text']}")
        for option in question["options"]:
            print(f"   {option}")
        print_green(f"Answer: {question['answer']}")

    input("\nPress Enter to continue...")


def create_topic_screen(sock, send_request):
    """
    Ask the user for a topic title and questions,
    then send them to the server to create a new topic.
    """
    print_blue("\n========== CREATE NEW TOPIC ==========")
    title = input("Enter new topic title (or '0' to cancel): ").strip()

    if title == "0" or title == "":
        return

    questions = []

    while True:
        q_text = input("\nQuestion text: ").strip()

        if q_text == "":
            print_red("[!] Question cannot be empty.")
            continue

        a = input("Option A: ").strip()
        b = input("Option B: ").strip()
        c = input("Option C: ").strip()
        d = input("Option D: ").strip()

        if not a or not b or not c or not d:
            print_red("[!] Options cannot be empty.")
            continue

        options = [f"A) {a}", f"B) {b}", f"C) {c}", f"D) {d}"]

        while True:
            ans = input("Correct answer (A/B/C/D): ").strip().upper()
            if ans in ["A", "B", "C", "D"]:
                break
            print_red("[!] Enter A, B, C or D.")

        questions.append({
            "text": q_text,
            "options": options,
            "answer": ans
        })

        more = input("Add another question? (y/n): ").strip().lower()
        if more != "y":
            break

    res = send_request(sock, {
        "action": "create_topic",
        "title": title,
        "questions": questions
    })

    if res["status"] == "OK":
        print_green(f"[+] {res['message']}")
    else:
        print_red(f"[!] Server Error: {res['message']}")


def edit_or_delete_topic_screen(sock, username, send_request, input_int, mode):
    """
    Show all topics and let the user delete a topic (mode='delete')
    or change its title and add a new question (mode='update').
    """
    res = send_request(sock, {"action": "list_topics"})

    if res["status"] != "OK":
        print_red(f"[!] Server Error: {res['message']}")
        return

    print_blue("\n========== TOPIC LIST ==========")
    print_yellow(f"{'ID':<5} {'Topic Title':<25} {'Author'}")
    print("-" * 50)

    for topic in res["data"]:
        author = topic["author"]
        if author == username:
            author += " (You)"
        print(f"{topic['id']:<5} {topic['title']:<25} {author}")

    tid = input_int("Enter Topic ID (0 to cancel): ", 0)

    if tid == 0:
        return

    if mode == "delete":
        res = send_request(sock, {
            "action": "delete_topic",
            "topic_id": tid
        })

    elif mode == "update":
        new_title = input("Enter new topic title (leave blank to keep old): ").strip()
        updated_questions = []

        more = input("Add a new question? (y/n): ").strip().lower()

        if more == "y":
            topic_res = send_request(sock, {
                "action": "get_topic",
                "topic_id": tid
            })

            if topic_res["status"] != "OK":
                print_red(f"[!] Server Error: {topic_res['message']}")
                return

            updated_questions = topic_res["data"]["questions"]

            while True:
                q_text = input("Question text: ").strip()
                if q_text:
                    break
                print_red("[!] Question cannot be empty.")

            while True:
                a = input("Option A: ").strip()
                b = input("Option B: ").strip()
                c = input("Option C: ").strip()
                d = input("Option D: ").strip()

                if a and b and c and d:
                    break
                print_red("[!] Options cannot be empty.")

            options = [f"A) {a}", f"B) {b}", f"C) {c}", f"D) {d}"]

            while True:
                ans = input("Correct answer (A/B/C/D): ").strip().upper()
                if ans in ["A", "B", "C", "D"]:
                    break
                print_red("[!] Enter A, B, C or D.")

            updated_questions.append({
                "text": q_text,
                "options": options,
                "answer": ans
            })

        res = send_request(sock, {
            "action": "update_topic",
            "topic_id": tid,
            "title": new_title,
            "questions": updated_questions
        })

    else:
        return

    if res["status"] == "OK":
        print_green(f"[+] {res['message']}")
    else:
        print_red(f"[!] Server Error: {res['message']}")


def topics_menu(sock, username, send_request, input_int):
    """
    Show the topic menu to view, create, edit, or delete topics.
    """
    while True:
        print_blue("\n========================================")
        print_blue("          TOPIC SETS MANAGER")
        print_blue("========================================")
        print("[1] View All Topics & Questions")
        print("[2] Create New Topic Set")
        print("[3] Edit My Topic")
        print("[4] Delete My Topic")
        print("[0] Back")

        choice = input_int("Choose option: ", 0, 4)

        if choice == 1:
            view_topics_screen(sock, username, send_request, input_int)

        elif choice == 2:
            create_topic_screen(sock, send_request)

        elif choice == 3:
            edit_or_delete_topic_screen(sock, username, send_request, input_int, "update")

        elif choice == 4:
            edit_or_delete_topic_screen(sock, username, send_request, input_int, "delete")

        elif choice == 0:
            return


def play_quiz_screen(sock, room_id, send_request):
    """
    Run the quiz game on the client: wait for players, show questions,
    send answers, wait for round results, and show the final scores.
    """
    last_count = -1

    while True:
        res = send_request(sock, {
            "action": "get_room_state",
            "room_id": room_id
        })

        if res["status"] != "OK":
            print_red(f"[!] Server Error: {res['message']}")
            return

        state = res["data"]

        if state["status"] == "PLAYING":
            break

        if state["status"] == "FINISHED":
            return

        count = state["player_count"]

        if count != last_count:
            print_yellow(f"Waiting for players ({count}/{state['max_players']})...")
            last_count = count

        time.sleep(1)

    print_green("[+] All players ready!")

    for i in range(3, 0, -1):
        print_yellow(f"Starting in {i}...")
        time.sleep(1)

    while True:
        res = send_request(sock, {
            "action": "get_question",
            "room_id": room_id
        })

        if res["status"] != "OK":
            print_red(f"[!] Server Error: {res['message']}")
            return

        question = res["data"]

        if question["game_over"]:
            break

        q_index = question["q_index"]
        time_limit = question["time_limit"]

        print_blue("\n==================================================")
        print_blue(f"ROOM #{room_id} | QUESTION {question['question_num']}/{question['total_questions']} | TIME LIMIT: {time_limit}s")
        print_blue("==================================================")
        print(question["text"])

        for option in question["options"]:
            print(f"   {option}")

        while True:
            choice = input("\nYour answer (A/B/C/D): ").strip().upper()

            if choice in ["A", "B", "C", "D"]:
                break

            print_red("[!] Enter A, B, C or D.")

        res = send_request(sock, {
            "action": "submit_answer",
            "room_id": room_id,
            "q_index": q_index,
            "choice": choice
        })

        if res["status"] != "OK":
            print_red(f"[!] Server Error: {res['message']}")
            if res["message"] != "You already answered this question.":
                return
        else:
            answer = res["data"]

            if answer["status"] == "TIMEOUT":
                print_red("[!] Time is up! Your answer was too late.")
            else:
                print_green(f"[+] Answer '{choice}' sent in {answer['elapsed']}s!")

        print_yellow("Waiting for round results...")

        while True:
            res = send_request(sock, {
                "action": "wait_round",
                "room_id": room_id,
                "q_index": q_index
            })

            if res["status"] != "OK":
                print_red(f"[!] Server Error: {res['message']}")
                return

            result = res["data"]

            if result["round_finished"]:
                break

            time.sleep(0.5)

        print_blue(f"\n--- ROUND {q_index + 1} RESULTS (Correct: {result['correct_answer']}) ---")

        for player in result["results"]:
            player_choice = player["choice"]

            if player["status"] == "TIMEOUT":
                player_choice = "TIMEOUT"

            line = f"{player['username']}: {player_choice} ({player['time']}s) -> +{player['points']} pts | Room Total: {player['total_score']} pts"
            if player["status"] == "CORRECT":
                print_green(line)
            else:
                print_red(line)

        if result["game_over"]:
            break

        print_yellow("Next question in 2 seconds...")
        time.sleep(2)

    res = send_request(sock, {
        "action": "get_final_results",
        "room_id": room_id
    })

    if res["status"] != "OK":
        print_red(f"[!] Server Error: {res['message']}")
        return

    print_blue("\n==================================================")
    print_blue(f"           ROOM #{room_id} - FINAL RESULTS")
    print_blue("==================================================")

    for i, player in enumerate(res["data"]["standings"], 1):
        winner = ""

        if player["winner"]:
            winner = " <-- WINNER!"
            print_green(f"{i}. {player['username']} - {player['score']} pts{winner}")
        else:
            print(f"{i}. {player['username']} - {player['score']} pts")

    print_blue("==================================================")
    print_green("Scores saved to users.json!")
    input("Press Enter to continue...")


def rooms_menu(sock, username, send_request, input_int):
    """
    Show all open game rooms and let the user join a room,
    create a new room, or refresh the list.
    """
    while True:
        res = send_request(sock, {"action": "list_rooms"})

        if res["status"] != "OK":
            print_red(f"[!] Server Error: {res['message']}")
            return

        print_blue("\n==================================================")
        print_blue("                   GAME ROOMS")
        print_blue("==================================================")
        print_yellow(f"{'Room ID':<10} {'Topic (Author)':<35} {'Players':<10} {'Timer':<8} {'Status'}")
        print("-" * 75)

        if not res["data"]:
            print_yellow("No available rooms.")

        for room in res["data"]:
            topic = f"{room['topic_title']} ({room['author']})"
            players = f"{room['players']}/{room['max_players']}"
            timer = f"{room['time_limit']}s"

            print(f"{room['room_id']:<10} {topic:<35} {players:<10} {timer:<8} {room['status']}")

        print("-" * 75)
        print("[1] Join Room by ID")
        print("[2] Create New Room (1 = Solo, 2-6 = Multiplayer)")
        print("[3] Refresh")
        print("[0] Back")

        choice = input_int("Choose option: ", 0, 3)

        if choice == 0:
            return

        elif choice == 1:
            room_id = input_int("Enter Room ID (0 to cancel): ", 0)

            if room_id == 0:
                continue

            res = send_request(sock, {
                "action": "join_room",
                "room_id": room_id
            })

            if res["status"] == "OK":
                print_green(f"[+] {res['message']}")
                play_quiz_screen(sock, room_id, send_request)
            else:
                print_red(f"[!] Server Error: {res['message']}")

        elif choice == 2:
            res = send_request(sock, {"action": "list_topics"})

            if res["status"] != "OK":
                print_red(f"[!] Server Error: {res['message']}")
                continue

            print_blue("\n========== SELECT TOPIC ==========")

            for topic in res["data"]:
                print(f"{topic['id']}. {topic['title']} (by {topic['author']})")

            topic_id = input_int("Select Topic ID (0 to cancel): ", 0)

            if topic_id == 0:
                continue

            max_players = input_int("Players (1 = Solo, 2-6 = Multiplayer): ", 1, 6)
            time_limit = input_int("Time limit per question (5-60 sec): ", 5, 60)

            res = send_request(sock, {
                "action": "create_room",
                "topic_id": topic_id,
                "max_players": max_players,
                "time_limit": time_limit
            })

            if res["status"] == "OK":
                print_green(f"[+] {res['message']}")
                play_quiz_screen(sock, res["data"]["room_id"], send_request)
            else:
                print_red(f"[!] Server Error: {res['message']}")

        elif choice == 3:
            continue