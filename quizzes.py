# Yusupov Mamur
import json
import os

QUIZZES_FILE = "quizzes.json"


# 3 default topics from SYSTEM, so the quiz can be played right away
def get_default_topics():
    topics = [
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
                {
                    "text": "Which part of the OS manages CPU, memory and devices?",
                    "options": ["A) Browser", "B) Kernel", "C) Compiler", "D) Desktop"],
                    "answer": "B",
                },
                {
                    "text": "What is a program that is currently running called?",
                    "options": ["A) File", "B) Folder", "C) Process", "D) Driver"],
                    "answer": "C",
                },
            ],
        },
        {
            "id": 2,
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
                {
                    "text": "Which keyword is used to create a function?",
                    "options": ["A) func", "B) def", "C) function", "D) lambda"],
                    "answer": "B",
                },
                {
                    "text": "What does len([1, 2, 3]) return?",
                    "options": ["A) 1", "B) 2", "C) 3", "D) 6"],
                    "answer": "C",
                },
            ],
        },
        {
            "id": 3,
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
                {
                    "text": "Which IP address means 'this computer' (localhost)?",
                    "options": ["A) 127.0.0.1", "B) 192.168.0.1", "C) 8.8.8.8", "D) 0.0.0.0"],
                    "answer": "A",
                },
                {
                    "text": "Which port is used by HTTP by default?",
                    "options": ["A) 21", "B) 22", "C) 80", "D) 443"],
                    "answer": "C",
                },
            ],
        },
    ]
    return topics


def load_quizzes():
    """
    Load all quiz topics from QUIZZES_FILE.
    If the file does not exist, create it with the default SYSTEM topics.
    """
    if not os.path.exists(QUIZZES_FILE):
        data = get_default_topics()
        save_quizzes(data)
        return data

    with open(QUIZZES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_quizzes(quizzes):
    with open(QUIZZES_FILE, "w", encoding="utf-8") as f:
        json.dump(quizzes, f, indent=2, ensure_ascii=False)


# READ - short list of all topics for the table
def get_all_topics():
    quizzes = load_quizzes()
    result = []

    for t in quizzes:
        result.append({
            "id": t["id"],
            "title": t["title"],
            "author": t["author"],
            "count": len(t["questions"]),
        })

    return {"status": "OK", "data": result}


# READ - one full topic with all questions
def get_topic_by_id(topic_id):
    quizzes = load_quizzes()

    for t in quizzes:
        if t["id"] == topic_id:
            return {"status": "OK", "data": t}

    return {"status": "ERROR", "message": f"Topic #{topic_id} not found."}


# CREATE - add new topic from user
def create_topic(author, title, questions):
    if title.strip() == "" or len(questions) < 1:
        return {"status": "ERROR", "message": "Title and at least 1 question are required."}

    quizzes = load_quizzes()
    new_id = max([t["id"] for t in quizzes], default=0) + 1

    new_topic = {
        "id": new_id,
        "title": title.strip(),
        "author": author,
        "questions": questions,
    }
    quizzes.append(new_topic)
    save_quizzes(quizzes)

    return {"status": "OK", "message": f"Topic #{new_id} '{title.strip()}' created!"}


# UPDATE - only the author can edit his topic
def update_topic(topic_id, username, new_title, updated_questions):
    quizzes = load_quizzes()

    for t in quizzes:
        if t["id"] == topic_id:
            if t["author"] != username:
                return {"status": "ERROR", "message": f"Access denied! Only author '{t['author']}' can edit or delete this topic."}

            if new_title.strip() != "":
                t["title"] = new_title.strip()

            if len(updated_questions) > 0:
                t["questions"] = updated_questions

            save_quizzes(quizzes)
            return {"status": "OK", "message": f"Topic #{topic_id} updated!"}

    return {"status": "ERROR", "message": "Topic not found."}


# DELETE - only the author can delete his topic
def delete_topic(topic_id, username):
    quizzes = load_quizzes()

    for t in quizzes:
        if t["id"] == topic_id:
            if t["author"] != username:
                return {"status": "ERROR", "message": f"Access denied! Only author '{t['author']}' can edit or delete this topic."}

            quizzes.remove(t)
            save_quizzes(quizzes)
            return {"status": "OK", "message": f"Topic #{topic_id} deleted!"}

    return {"status": "ERROR", "message": "Topic not found."}