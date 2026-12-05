import time
import auth
import quizzes

MIN_PLAYERS = 1
MAX_PLAYERS = 6
MIN_TIME_LIMIT = 5
MAX_TIME_LIMIT = 60

rooms = {}
next_room_id = 101


def list_rooms():
    pass


def create_room(username, topic_id, max_players, time_limit):
    pass


def join_room(room_id, username):
    pass


def get_room_state(room_id):
    pass


def get_question(room_id):
    pass


def submit_answer(room_id, username, q_index, choice):
    pass


def wait_round(room_id, q_index):
    pass


def get_final_results(room_id, username):
    pass


def remove_player_from_rooms(username):
    pass