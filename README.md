# Python CLI Quiz Application

A feature-rich command-line quiz application built with Python. Loads questions
from a JSON file and runs interactive timed quizzes with multiple categories,
difficulty levels, high scores, history tracking, and player statistics.
Built entirely with the Python standard library - no external dependencies required.

---

## Table of Contents

- Features
- Project Structure
- Requirements
- Installation
- How to Play
- Menu Options
- Grading System
- Bonus Points
- Data Files
- Technical Details
- Adding New Questions
- Screenshots
- Future Enhancements
- Author

---

## Features

- 6 Categories: Science, History, Geography, Technology, Literature, and Sports
- 3 Difficulty Levels: Easy, Medium, and Hard
- Timed Questions: 20-second countdown per question using Python threading
- Real-time Feedback: See correct/incorrect after each answer with the right answer shown
- Bonus Points: Earn up to 2 extra points for answering quickly
- High Scores Leaderboard: Top 10 scores saved persistently
- Quiz History: Every completed quiz saved with date, category, difficulty, score, and grade
- Player Statistics: Total quizzes, average score, best score, favorite category, and per-category accuracy
- Flexible Quiz Setup: Choose any category, difficulty, and question count
- Full Input Validation: Every user input validated with clear error messages
- Clean Terminal UI: Organized output with dividers and clear formatting
- Zero Dependencies: Uses only the Python standard library

---

## Project Structure

    quiz-app/
    │
    ├── main.py                 # Entry point and main menu system
    ├── questions.json          # Question bank (30 questions across 6 categories)
    ├── high_scores.json        # Top 10 leaderboard (auto-generated on first run)
    ├── history.json            # Complete quiz history (auto-generated on first run)
    ├── README.md               # Project documentation
    ├── requirements.txt        # No installs needed - standard library only
    ├── .gitignore              # Git ignore rules
    │
    └── utils/
        ├── __init__.py         # Package initialization
        ├── quiz_engine.py      # Core quiz logic: filtering, scoring, results
        ├── storage.py          # All JSON file operations
        ├── timer.py            # Countdown timer using threading
        └── stats.py            # Player statistics and display

---

## Requirements

- Python 3.10 or higher
- Git
- VS Code or any text editor
- No external libraries or pip installations required

---

## Installation

Step 1 - Clone the repository:

    git clone https://github.com/YOUR_USERNAME/quiz-app.git
    cd quiz-app

Step 2 - Verify Python installation:

    python --version

Make sure you see Python 3.10 or higher.
Download from https://www.python.org/downloads if needed.

Step 3 - Run the application:

    python main.py

No packages to install. The application uses only the Python standard library.

---

## How to Play

1.  Launch the application - run python main.py in your terminal
2.  Enter your name when prompted
3.  Select a category: Science, History, Geography, Technology, Literature, Sports, or All
4.  Select difficulty: Easy, Medium, Hard, or All Difficulties
5.  Choose question count: 5, 10, or 15 questions
6.  Confirm your setup and type y to start
7.  Answer each question by typing A, B, C, or D within 20 seconds
8.  See immediate feedback after each answer
9.  View your final score, grade, time, and full question summary
10. Your score is automatically saved to high scores and history

---

## Menu Options

    Option                  Key     Description
    -------                 ---     -----------
    Start New Quiz          1       Begin a quiz with custom settings
    View High Scores        2       Display the top 10 leaderboard
    View Quiz History       3       Show all past quiz sessions
    View My Statistics      4       See your personal stats and accuracy
    Exit                    5       Exit the application

---

## Grading System

    Percentage          Grade
    ----------          -----
    90% - 100%          A
    80% - 89%           B
    70% - 79%           C
    60% - 69%           D
    Below 60%           F

---

## Bonus Points

Speed matters. Bonus points are awarded based on average time per question:

    Average Time Per Question       Bonus Points
    -------------------------       ------------
    Under 5 seconds                 +2 points
    Under 10 seconds                +1 point
    10 seconds or more              No bonus

Bonus points are added to your raw score but capped at the total questions.

---

## Data Files

questions.json
    The question bank. Contains all quiz questions organized by category
    and difficulty. Edit this file to add or modify questions.

high_scores.json
    Auto-generated after your first quiz. Stores the top 10 high scores.
    Each entry contains: player name, score, percentage, category,
    difficulty, date, and time taken.
    Sorted by percentage then by time for ties.

history.json
    Auto-generated after your first quiz. Stores every completed quiz.
    Each entry contains: player name, score, percentage, category,
    difficulty, date, time taken, and letter grade.

---

## Technical Details

Timer Implementation
    The countdown timer uses Python threading to run in a separate daemon
    thread. This allows the timer to count down while waiting for user
    input. When it reaches zero the question is marked wrong automatically.

Question Selection
    Questions are filtered by category and difficulty then randomly selected
    using random.sample() to ensure fair selection without duplicates.

Data Persistence
    All data stored in human-readable JSON format with indentation.
    The storage module handles missing files and corrupted JSON gracefully.

Input Validation
    Every user input is validated throughout the application:
    - Name must contain at least one letter
    - Menu choices must be valid numbers within range
    - Answer inputs checked for A B C or D (case-insensitive)
    - Yes/No prompts accept y, yes, n, or no (case-insensitive)

Statistics Calculation
    Player statistics are calculated by filtering the history file for
    entries matching the player name (case-insensitive). Category accuracy
    is computed by averaging all percentage scores within each category.

---

## Adding New Questions

Edit questions.json and follow this format for each question:

    {
        "question": "Your question text goes here?",
        "choices": {
            "A": "First answer choice",
            "B": "Second answer choice",
            "C": "Third answer choice",
            "D": "Fourth answer choice"
        },
        "correct_answer": "A",
        "category": "Science",
        "difficulty": "easy"
    }

Rules:
- correct_answer must be one of: A, B, C, or D
- difficulty must be one of: easy, medium, or hard
- Each question must have exactly four choices labeled A, B, C, and D
- Validate your JSON before saving (use jsonlint.com if unsure)

---

## Screenshots

Main Menu:

    ============================================================
               PYTHON CLI QUIZ APPLICATION
    ============================================================
      1. Start New Quiz
      2. View High Scores (Leaderboard)
      3. View Quiz History
      4. View My Statistics
      5. Exit
    ------------------------------------------------------------

Question Display:

    ============================================================
      QUESTION 3 of 10
      Category: Science  |  Difficulty: MEDIUM
    ------------------------------------------------------------
      What is the powerhouse of the cell?
    ------------------------------------------------------------
        A) Nucleus
        B) Ribosome
        C) Mitochondria
        D) Endoplasmic Reticulum
    ------------------------------------------------------------
      Timer: 20 seconds remaining...
      Your answer (A/B/C/D):

Results Screen:

    ============================================================
      QUIZ COMPLETE
    ============================================================
      Player              : John
      Category            : All Categories
      Difficulty          : All Difficulties
      Correct Answers     : 8 out of 10
      Percentage          : 80.00%
      Bonus Points        : +1 (fast answers)
      Final Score         : 9 out of 10
      Grade               : B
      Total Time          : 85.42 seconds
      Avg Time/Question   : 8.54 seconds
    ------------------------------------------------------------

Statistics Display:

    ============================================================
      PLAYER STATISTICS: JOHN
    ============================================================
      Total Quizzes Taken     : 5
      Average Score           : 78.40%
      Best Score              : 92.00%
      Favorite Category       : Science
    ------------------------------------------------------------
      ACCURACY BY CATEGORY:
        Science               : 85.00%  ################
        History               : 72.50%  ##############
        Geography             : 80.00%  ################
        Technology            : 75.00%  ###############
    ============================================================

---

## Future Enhancements

- Multiplayer mode: two players take turns answering questions
- Custom timer duration: let users set their own time limit
- Question hints: hint option that reduces timer or costs points
- Export results to CSV
- Flask web interface
- Fetch questions from an online trivia API
- Practice mode: untimed for learning without pressure
- Daily challenges: curated questions that change every day

---

## Git History

- Commit 1  - Initial project setup with folder structure
- Commit 2  - Created question bank with 30 questions across 6 categories
- Commit 3  - Implemented main menu system
- Commit 4  - Built quiz engine with filtering and question selection
- Commit 5  - Added countdown timer using threading
- Commit 6  - Implemented answer validation and real-time feedback
- Commit 7  - Added scoring system with bonus points
- Commit 8  - Built results screen with full question summary
- Commit 9  - Implemented JSON storage for high scores and history
- Commit 10 - Added player statistics and category accuracy display
- Commit 11 - Final cleanup and bug fixes
- Commit 12 - Added professional README

---

## Author

Talal Abdullah Al-Bulushi
Computer Engineering Student

GitHub  : https://github.com/V0ID-8
Email   : talal.abdullah88@gmail.com

---

Built with Python standard library only.
demonstrating clean code, 
modular design, and professional Git practices.