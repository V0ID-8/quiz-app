"""
Quiz Application - Main Entry Point

A Python CLI Quiz Application that loads questions from a JSON file
and runs an interactive timed quiz in the terminal.
Supports multiple categories, tracks scores, saves high scores,
and stores full quiz history.

Author: Computer Engineering Student Project
Version: 1.0.0
"""

import os
import sys
import time

# Add project root to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.storage import (
    load_questions,
    load_categories,
    load_high_scores,
    load_history,
    add_high_score,
    save_history_entry,
    initialize_empty_files
)
from utils.quiz_engine import (
    filter_questions,
    select_questions,
    run_quiz,
    display_results
)
from utils.stats import calculate_player_stats, display_stats


# ---------------------------------------------------------------------------
# Display Functions
# ---------------------------------------------------------------------------

def print_header():
    """Print the application header."""
    print("\n" + "=" * 60)
    print("           PYTHON CLI QUIZ APPLICATION")
    print("=" * 60)


def print_main_menu():
    """Print the main menu options."""
    print("\n  MAIN MENU")
    print("-" * 60)
    print("  1. Start New Quiz")
    print("  2. View High Scores (Leaderboard)")
    print("  3. View Quiz History")
    print("  4. View My Statistics")
    print("  5. Exit")
    print("-" * 60)


def print_divider():
    """Print a simple divider line."""
    print("-" * 60)


# ---------------------------------------------------------------------------
# Input Validation Functions
# ---------------------------------------------------------------------------

def get_valid_name():
    """
    Get a valid player name from the user.
    Name must be non-empty and contain at least one letter.

    Returns:
        str: Validated player name.
    """
    while True:
        name = input("\n  Enter your name: ").strip()
        if name and any(c.isalpha() for c in name):
            return name
        print("  Invalid name. Please enter a name with at least one letter.")


def get_menu_choice():
    """
    Get a valid menu choice (1-5).

    Returns:
        int: Menu choice.
    """
    while True:
        choice = input("\n  Enter your choice (1-5): ").strip()
        if choice in ["1", "2", "3", "4", "5"]:
            return int(choice)
        print("  Invalid choice. Please enter a number from 1 to 5.")


def get_category_choice(categories):
    """
    Let user select a category or all categories.

    Args:
        categories (list): List of available category names.

    Returns:
        str: Selected category or "All Categories".
    """
    print("\n  SELECT CATEGORY")
    print("-" * 60)
    print("  0. All Categories")
    for i, category in enumerate(categories, 1):
        print(f"  {i}. {category}")
    print("-" * 60)

    while True:
        choice = input("  Enter your choice: ").strip()
        if choice == "0":
            return "All Categories"
        try:
            index = int(choice) - 1
            if 0 <= index < len(categories):
                return categories[index]
        except ValueError:
            pass
        print(f"  Invalid choice. Please enter a number from 0 to {len(categories)}.")


def get_difficulty_choice():
    """
    Let user select difficulty level or all difficulties.

    Returns:
        str: Selected difficulty or "All Difficulties".
    """
    difficulties = ["easy", "medium", "hard"]

    print("\n  SELECT DIFFICULTY")
    print("-" * 60)
    print("  0. All Difficulties")
    for i, diff in enumerate(difficulties, 1):
        print(f"  {i}. {diff.capitalize()}")
    print("-" * 60)

    while True:
        choice = input("  Enter your choice: ").strip()
        if choice == "0":
            return "All Difficulties"
        try:
            index = int(choice) - 1
            if 0 <= index < len(difficulties):
                return difficulties[index]
        except ValueError:
            pass
        print(f"  Invalid choice. Please enter a number from 0 to {len(difficulties)}.")


def get_question_count(max_available):
    """
    Let user select how many questions they want.
    Only allows 5, 10, or 15, capped at available questions.

    Args:
        max_available (int): Maximum questions available in filtered pool.

    Returns:
        int: Number of questions selected.
    """
    options = [5, 10, 15]
    # Filter options to those that are possible
    valid_options = [opt for opt in options if opt <= max_available]

    # Always include the smallest available count
    if not valid_options:
        valid_options = [max_available]

    print("\n  SELECT NUMBER OF QUESTIONS")
    print("-" * 60)

    for i, opt in enumerate(valid_options, 1):
        print(f"  {i}. {opt} Questions")
    print("-" * 60)

    while True:
        choice = input("  Enter your choice: ").strip()
        try:
            index = int(choice) - 1
            if 0 <= index < len(valid_options):
                return valid_options[index]
        except ValueError:
            pass
        print(f"  Invalid choice. Please enter a number from 1 to {len(valid_options)}.")


def get_yes_no(prompt):
    """
    Get a yes/no answer from the user.

    Args:
        prompt (str): The prompt to display.

    Returns:
        bool: True for yes, False for no.
    """
    while True:
        choice = input(f"  {prompt} (y/n): ").strip().lower()
        if choice in ["y", "yes"]:
            return True
        elif choice in ["n", "no"]:
            return False
        print("  Please enter 'y' for yes or 'n' for no.")


# ---------------------------------------------------------------------------
# Menu Action Functions
# ---------------------------------------------------------------------------

def start_new_quiz():
    """Handle the complete new quiz flow from setup to results."""
    print_header()

    # Get player name
    player_name = get_valid_name()

    # Load questions and categories
    questions = load_questions()
    categories = load_categories()

    if not questions:
        print("\n  ERROR: No questions found. Please check questions.json file.")
        return

    # Quiz setup
    category = get_category_choice(categories)
    difficulty = get_difficulty_choice()

    # Filter questions
    filtered_pool = filter_questions(questions, category, difficulty)

    if not filtered_pool:
        print(f"\n  No questions found for Category: {category}, Difficulty: {difficulty}.")
        print("  Please try different selections.")
        return

    print(f"\n  Questions available: {len(filtered_pool)}")

    # Get question count
    num_questions = get_question_count(len(filtered_pool))

    # Confirm and start
    print("\n" + "=" * 60)
    print("  QUIZ SETUP SUMMARY")
    print("-" * 60)
    print(f"  Player     : {player_name}")
    print(f"  Category   : {category}")
    print(f"  Difficulty : {difficulty}")
    print(f"  Questions  : {num_questions}")
    print("=" * 60)

    if not get_yes_no("Start the quiz now?"):
        print("\n  Quiz cancelled. Returning to main menu...")
        return

    # Select and run quiz
    selected_questions = select_questions(filtered_pool, num_questions)
    results = run_quiz(selected_questions, player_name, category, difficulty)

    # Display results
    display_results(results)

    # Save to history
    save_history_entry(
        player_name=results["player_name"],
        score=results["correct_answers"],
        total_questions=results["total_questions"],
        percentage=results["percentage"],
        category=results["category"],
        difficulty=results["difficulty"],
        time_taken=results["total_time"],
        grade=results["grade"]
    )

    # Save to high scores
    add_high_score(
        player_name=results["player_name"],
        score=results["correct_answers"],
        total_questions=results["total_questions"],
        percentage=results["percentage"],
        category=results["category"],
        difficulty=results["difficulty"],
        time_taken=results["total_time"]
    )

    print("\n  Results saved to history and high scores!")


def view_high_scores():
    """Display the high scores leaderboard."""
    print_header()
    print("\n  HIGH SCORES LEADERBOARD (Top 10)")
    print("=" * 60)

    high_scores = load_high_scores()

    if not high_scores:
        print("\n  No high scores yet. Play a quiz to set a record!")
        print("=" * 60)
        return

    print(f"  {'Rank':<6} {'Player':<15} {'Score':<10} {'Category':<15} {'Date':<20}")
    print("-" * 60)

    for i, entry in enumerate(high_scores, 1):
        player = entry.get("player_name", "Unknown")[:14]
        score = entry.get("score", "N/A")
        category = entry.get("category", "N/A")[:14]
        date = entry.get("date", "N/A")[:19]
        print(f"  {i:<6} {player:<15} {score:<10} {category:<15} {date:<20}")

    print("=" * 60)


def view_quiz_history():
    """Display the full quiz history."""
    print_header()
    print("\n  QUIZ HISTORY")
    print("=" * 60)

    history = load_history()

    if not history:
        print("\n  No quiz history yet. Play a quiz to create history!")
        print("=" * 60)
        return

    print(f"  {'#':<4} {'Date':<20} {'Category':<15} {'Difficulty':<12} {'Score':<10} {'Grade':<7}")
    print("-" * 60)

    for i, entry in enumerate(history, 1):
        date = entry.get("date", "N/A")[:19]
        category = entry.get("category", "N/A")[:14]
        difficulty = entry.get("difficulty", "N/A")[:11]
        score = entry.get("score", "N/A")
        grade = entry.get("grade", "N/A")
        print(f"  {i:<4} {date:<20} {category:<15} {difficulty:<12} {score:<10} {grade:<7}")

    print("=" * 60)
    print(f"  Total quizzes played: {len(history)}")


def view_statistics():
    """Display statistics for a player."""
    print_header()

    player_name = get_valid_name()
    stats = calculate_player_stats(player_name)
    display_stats(stats)


# ---------------------------------------------------------------------------
# Main Application Loop
# ---------------------------------------------------------------------------

def main():
    """
    Main application entry point.
    Initializes files and runs the main menu loop.
    """
    # Initialize empty JSON files if they don't exist
    initialize_empty_files()

    # Verify questions file exists and has content
    if not os.path.exists("questions.json"):
        print("ERROR: questions.json not found!")
        print("Please make sure the questions.json file is in the same directory as main.py")
        sys.exit(1)

    questions = load_questions()
    if not questions:
        print("ERROR: No questions loaded from questions.json!")
        print("Please check that the file contains valid question data.")
        sys.exit(1)

    while True:
        print_header()
        print_main_menu()

        choice = get_menu_choice()

        if choice == 1:
            start_new_quiz()
        elif choice == 2:
            view_high_scores()
        elif choice == 3:
            view_quiz_history()
        elif choice == 4:
            view_statistics()
        elif choice == 5:
            print("\n" + "=" * 60)
            print("  Thank you for playing! Goodbye!")
            print("=" * 60)
            sys.exit(0)

        # Pause before showing menu again
        if choice in [2, 3, 4]:
            input("\n  Press Enter to return to main menu...")


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    main()