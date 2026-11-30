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


def join_room(username, room_id):
    pass


def wait_for_players(room_id):
    pass


def get_question(room_id, round_index):
    pass


def submit_answer(username, room_id, round_index, choice):
    pass


def wait_round_results(room_id, round_index):
    pass


def finish_game(username, room_id):
    pass


def remove_player(username):
    pass
