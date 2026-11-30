import json

QUIZZES_FILE = "quizzes.json"

DEFAULT_TOPICS = [
    {
        "id": 1,
        "title": "Operating Systems",
        "author": "SYSTEM",
        "questions": [
            {
                "text": "Which protocol is connection-oriented?",
                "options": ["A) UDP", "B) TCP", "C) ICMP", "D) ARP"],
                "answer": "B",
            },
            {
                "text": "What runs multiple tasks inside one server process?",
                "options": ["A) Threads", "B) Cables", "C) Fonts", "D) Printers"],
                "answer": "A",
            },
            {
                "text": "What does IPC stand for?",
                "options": [
                    "A) Internet Port Code",
                    "B) Inter Process Communication",
                    "C) Internal Packet Cache",
                    "D) Input Process Control",
                ],
                "answer": "B",
            },
        ],
    },
    {
        "id": 2,
        "title": "Computer Networks",
        "author": "SYSTEM",
        "questions": [
            {
                "text": "Which layer of OSI handles IP addressing?",
                "options": ["A) Physical", "B) Data Link", "C) Network", "D) Application"],
                "answer": "C",
            },
            {
                "text": "Which protocol does NOT guarantee packet delivery?",
                "options": ["A) TCP", "B) HTTP", "C) UDP", "D) SSH"],
                "answer": "C",
            },
            {
                "text": "How many bits are in an IPv4 address?",
                "options": ["A) 16", "B) 32", "C) 64", "D) 128"],
                "answer": "B",
            },
        ],
    },
    {
        "id": 3,
        "title": "Python Basics",
        "author": "SYSTEM",
        "questions": [
            {
                "text": "Which data type stores key-value pairs in Python?",
                "options": ["A) list", "B) tuple", "C) dict", "D) int"],
                "answer": "C",
            },
            {
                "text": "Which module is used to work with JSON in Python?",
                "options": ["A) json", "B) math", "C) random", "D) sys"],
                "answer": "A",
            },
            {
                "text": "Which function reads text from the user in console?",
                "options": ["A) print()", "B) scan()", "C) read()", "D) input()"],
                "answer": "D",
            },
        ],
    },
]


def load_quizzes():
    pass


def save_quizzes(topics):
    pass


def get_all_topics():
    pass


def get_topic_by_id(topic_id):
    pass


def create_topic(username, title, questions):
    pass


def update_topic(username, topic_id, new_title=None, new_questions=None):
    pass


def delete_topic(username, topic_id):
    pass
