# Multiplayer Quiz Arena

## Project Overview

Multiplayer Quiz Arena is a console-based Python application that allows users to participate in solo and multiplayer quizzes, create custom question sets, and compete on a global leaderboard.

The project was developed as part of the Operating Systems course to demonstrate client-server architecture, TCP socket programming, multithreading, and communication between processes.

## Features

### User Accounts
- User registration and login
- Password hashing using SHA-256
- Duplicate username validation
- Online and offline user status
- Persistent player statistics

### Game Modes
- Solo mode for one player
- Multiplayer mode for 2–6 players
- Game room creation and joining
- Automatic game start when the room is full
- Configurable time limit from 5 to 60 seconds per question
- Round results and final standings

### Topic Management
- View available topics and questions
- Create custom quiz topics
- Rename existing topics and add questions
- Delete personal topics
- Author-based editing and deletion permissions

### Default Quiz Topics
- Operating Systems
- Python Basics
- Computer Networks

Each default topic contains five questions.

### Scoring System
- 10 base points for each correct answer
- 1 bonus point for each full remaining second
- 0 points for incorrect or late answers
- Wins awarded to the highest-scoring players in multiplayer games when the top score is greater than zero

### Global Leaderboard
- Player ranking by total score
- Number of games played
- Number of wins
- Online and offline status

## Technologies Used

- Python 3
- TCP/IP sockets
- Multithreading
- JSON data storage
- SHA-256 password hashing
- ANSI terminal colors
- Git and GitHub

## Project Structure

| File | Description |
| --- | --- |
| server.py | TCP server, client connections, request handling, and server logs |
| client.py | Server connection, authentication menu, main menu, and leaderboard |
| client_screens.py | Topic management, game rooms, quiz interface, and game results |
| auth.py | User registration, authentication, statistics, and leaderboard logic |
| game.py | Game rooms, quiz rounds, timers, scoring, and final standings |
| quizzes.py | Default topics, question management, and JSON storage |
| colors.py | Colored console output |
| users.json | Automatically generated user accounts and statistics |
| quizzes.json | Automatically generated quiz topics and questions |
| .gitignore | Excludes generated data, cache files, and editor settings |
| README.md | Project documentation |

## System Architecture

The application uses a client-server architecture.

The server accepts TCP connections and handles each connected client in a separate thread. Clients communicate with the server using JSON requests and responses.

The server manages authentication, quiz topics, game rooms, scoring, and player statistics.

User accounts and quiz topics are stored in local JSON files, while active game rooms are maintained in server memory.

## Requirements

- Python 3
- Terminal or command prompt
- Git (optional, for cloning the repository)
- Local network connection for multiplayer games across different computers

No external Python packages are required.

## Installation

Clone the repository:

```bash
git clone https://github.com/AlxC0de/multiplayer-quiz-arena.git
```

Open the project directory:

```bash
cd multiplayer-quiz-arena
```

## How to Run

### 1. Start the Server

Open a terminal and run:

```bash
python server.py
```

The server listens on TCP port 5000.

### 2. Start the Client

Open another terminal and run:

```bash
python client.py
```

Enter the server IP address.

For local testing on the same computer, press Enter to use the default address:

```text
127.0.0.1
```

For multiplayer games across different computers, enter the local IP address of the computer running the server.

### 3. Play the Game

1. Register a new account or log in.
2. Select Play Quiz from the main menu.
3. Create a new room or join an existing room.
4. Select a quiz topic when creating a room.
5. Choose the number of players and the time limit.
6. Answer the questions using A, B, C, or D.
7. View the round results and final standings.

To test multiplayer mode on one computer, open multiple client terminals and use different user accounts.

## Operating Systems Concepts

The project demonstrates the following concepts:

- Client-server communication
- TCP socket programming
- Multithreaded server architecture
- Inter-process communication through sockets
- Concurrent client handling
- Shared server-side state
- File-based data persistence
- Connection and disconnection handling

## Team Members

| Name | Responsibility |
| --- | --- |
| Surayegin Aleksandr | Server architecture, networking, and console colors |
| Abidjanov Muhammad Ali | Client connection, authentication interface, and main menu |
| Abbosov Izzat | User authentication, account storage, and statistics |
| Toirov Asilbek | Game logic, rooms, timers, and scoring |
| Yusupov Mamur | Quiz topics, CRUD operations, and question storage |
| O'lmasov Mirjalol | Client screens, topic management interface, game interface, and documentation |

## Limitations

This application is designed for educational purposes and local network use.

- Network communication is not encrypted.
- Active game rooms are not preserved after a server restart.
- Data is stored in JSON files instead of a database.
- Console input does not automatically close when the question timer expires.

## Conclusion

Multiplayer Quiz Arena combines Python programming, networking, multithreading, and Operating Systems concepts in a practical multiplayer quiz application.

The project was developed collaboratively using Git and GitHub, with team members responsible for different components of the system.