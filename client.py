# Abidjanov Muhammad Ali
import json
import socket

import client_screens
from colors import print_green, print_red, print_blue, print_yellow

DEFAULT_IP = "127.0.0.1"
DEFAULT_PORT = 5000


def connect_to_server():
    """
    Ask for the server IP (or use DEFAULT_IP) and connect to the quiz server.
    Return the socket if it works, or None if it fails.
    """
    ip = input(
        f"Enter Server IP (press Enter for {DEFAULT_IP} if you are connecting to the same machine): "
    ).strip() or DEFAULT_IP
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((ip, DEFAULT_PORT))

        print_green("[+] Connected to server successfully!")
        return client_socket

    except (ValueError, OSError):
        print_red("[!] Could not connect to server.")
        return None


def send_request(client_socket, data):
    """
    Send a JSON request to the server and return the server's JSON reply.
    Return an error message if the connection is lost.
    """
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
    """
    Keep asking the user until they enter a valid number
    between min_val and max_val (if given).
    """
    while True:
        try:
            val = int(input(prompt))

        except ValueError:
            print_red("[!] Please enter a valid number.")
            continue

        if min_val is not None and val < min_val:
            print_red(f"[!] Minimum value is {min_val}.")
            continue

        if max_val is not None and val > max_val:
            print_red(f"[!] Maximum value is {max_val}.")
            continue

        return val


def auth_menu(client_socket):
    """
    Show the login and register menu and send the user's details to the server.
    Return the username if it works, or None to exit.
    """
    while True:
        print_blue("\n========== AUTHENTICATION ==========")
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
            print_green(f"[+] {res['message']}")
            return username

        else:
            print_red(f"[!] Server Error: {res['message']}")


def show_leaderboard(client_socket):
    """
    Get the leaderboard from the server and print it as a table.
    Online players are shown in green.
    """
    res = send_request(
        client_socket,
        {"action": "leaderboard"}
    )

    if res["status"] != "OK":
        print_red(f"[!] Error: {res['message']}")
        return

    print_blue("\n================ GLOBAL LEADERBOARD ================")
    print_yellow(f"{'Rank':<6} {'Player':<15} {'Games':<8} {'Wins':<8} {'Status':<10} {'Score'}")
    print("-" * 65)

    for i, row in enumerate(res["data"], 1):
        line = (
            f"{i:<6} "
            f"{row['username']:<15} "
            f"{row['games']:<8} "
            f"{row['wins']:<8} "
            f"{row['status']:<10} "
            f"{row['score']}"
        )
        if row["status"] == "ONLINE":
            print_green(line)
        else:
            print(line)

    input("\nPress Enter to continue...")


def main_menu(client_socket, username):
    """
    Show the main menu after login so the user can play, manage topics,
    view the leaderboard, or log out.
    """
    while True:
        print_blue("\n===================================")
        print_blue(f"       WELCOME, {username}!")
        print_blue("===================================")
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

            print_yellow("Goodbye!")
            break


def main():
    print_blue("========================================")
    print_blue("   WELCOME TO MULTIPLAYER QUIZ ARENA")
    print_blue("========================================")

    client_socket = connect_to_server()

    if client_socket is None:
        return

    try:
        username = auth_menu(client_socket)

        if username is not None:
            main_menu(client_socket, username)

    finally:
        client_socket.close()
        print_yellow("[+] Connection closed.")


main()