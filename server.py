import json
import socket
import threading
import time

import auth
import game
import quizzes

SERVER_IP = "0.0.0.0"
PORT = 5000

clients = []
online_users = []


def log(tag, message):
    pass


def send_json(client_socket, data):
    pass


def recv_json(client_socket):
    pass


def route_request(request, current_user):
    pass


def handle_client(client_socket, address):
    pass


def start_server():
    pass


if __name__ == "__main__":
    start_server()
