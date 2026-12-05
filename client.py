import json
import socket

import client_screens

DEFAULT_IP = "127.0.0.1"
DEFAULT_PORT = 5000


def connect_to_server():
    ip = input(f"Server IP [{DEFAULT_IP}]: ").strip() or DEFAULT_IP

    port_text = input(f"Server Port [{DEFAULT_PORT}]: ").strip()

    try:
        port = int(port_text) if port_text else DEFAULT_PORT

        if port < 1 or port > 65535:
            print("[!] Invalid port number.")
            return None

        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((ip, port))

        print("[+] Connected to server successfully!")
        return client_socket

    except (ValueError, OSError):
        print("[!] Could not connect to server.")
        return None


def send_request(client_socket, data):
    try:
        client_socket.send(json.dumps(data).encode())

        raw = client_socket.recv(8192).decode()

        if not raw:
            return {
                "status": "ERROR",
                "message": "Server closed connection."
            }

        return json.loads(raw)

    except (OSError, ValueError):
        return {
            "status": "ERROR",
            "message": "Connection to server lost."
        }


def validate_int(prompt, min_val=None, max_val=None):
    while True:
        try:
            val = int(input(prompt))

        except ValueError:
            print("[!] Please enter a valid number.")
            continue

        if min_val is not None and val < min_val:
            print(f"[!] Minimum value is {min_val}.")
            continue

        if max_val is not None and val > max_val:
            print(f"[!] Maximum value is {max_val}.")
            continue

        return val


def auth_menu(client_socket):
    while True:
        print("\n========== AUTHENTICATION ==========")
        print("[1] Login")
        print("[2] Register")
        print("[0] Exit")

        choice = validate_int("Choose option: ", 0, 2)

        if choice == 0:
            return None

        username = input("Username: ").strip()
        password = input("Password: ")

        if choice == 1:
            action = "login"
        else:
            action = "register"

        request = {
            "action": action,
            "username": username,
            "password": password
        }

        res = send_request(client_socket, request)

        if res["status"] == "OK":
            print(f"[+] {res['message']}")
            return username

        else:
            print(f"[!] Server Error: {res['message']}")


def show_leaderboard(client_socket):
    res = send_request(
        client_socket,
        {"action": "leaderboard"}
    )

    if res["status"] != "OK":
        print(f"[!] Error: {res['message']}")
        return

    print("\n================ GLOBAL LEADERBOARD ================")
    print(f"{'Rank':<6} {'Player':<15} {'Games':<8} {'Wins':<8} {'Status':<10} {'Score'}")
    print("-" * 65)

    for i, row in enumerate(res["data"], 1):
        print(
            f"{i:<6} "
            f"{row['username']:<15} "
            f"{row['games']:<8} "
            f"{row['wins']:<8} "
            f"{row['status']:<10} "
            f"{row['score']}"
        )

    input("\nPress Enter to continue...")


def main_menu(client_socket, username):
    while True:
        print("\n===================================")
        print(f"       WELCOME, {username}!")
        print("===================================")
        print("[1] Play Quiz (Join or Create Room)")
        print("[2] Topic Sets (View / Create / Edit / Delete)")
        print("[3] Global Leaderboard")
        print("[0] Logout & Exit")

        choice = validate_int("Choose option: ", 0, 3)

        if choice == 1:
            client_screens.rooms_menu(
                client_socket,
                username,
                send_request,
                validate_int
            )

        elif choice == 2:
            client_screens.topics_menu(
                client_socket,
                username,
                send_request,
                validate_int
            )

        elif choice == 3:
            show_leaderboard(client_socket)

        elif choice == 0:
            send_request(
                client_socket,
                {"action": "logout"}
            )

            print("Goodbye!")
            break


def main():
    print("========================================")
    print("   WELCOME TO MULTIPLAYER QUIZ ARENA")
    print("========================================")

    client_socket = connect_to_server()

    if client_socket is None:
        return

    try:
        username = auth_menu(client_socket)

        if username is not None:
            main_menu(client_socket, username)

    finally:
        client_socket.close()
        print("[+] Connection closed.")


if __name__ == "__main__":
    main()
