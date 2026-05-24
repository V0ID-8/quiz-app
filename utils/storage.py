
"""
Storage Module

Handles all JSON file operations for the quiz application:
- Loading questions from the question bank
- Saving and loading high scores
- Saving and loading quiz history
"""

import json
import os


def load_json_file(filepath):
    """
    load and parse a JSON file.
    
    Args:
        filepath (str): The path to the JSON file.
        
    Returns:
        dict/list: parsed JSON data, or empty dict/list if file doesn't exist or is invalid.
    """
    if not os.path.exists(filepath):
        return {}
    
    try:
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data
    except (json.JSONDecodeError, IOError): 
        return {}
    

def save_json_file(filepath, data):
    """
    Save data to a JSON file.
        
    Args:
        filepath (str): The path to the JSON file.
        data (dict/list): The data to save.
    """
    with open(filepath, "w", encoding="utf-8") as file:
         json.dump(data, file, indent=4, ensure_ascii=False)



def load_questions(filepath="questions.json"):
    """
    Load quiz questions from a JSON file.
    
    Args:
        filepath (str): The path to the questions JSON file.
    
    Returns:
        list: A list of question dictionaries.
    """

    data = load_json_file(filepath)
    if "questions" in data:
        return data["questions"]
    return []


def load_categories(filepath="questions.json"):
    """
    Load quiz categories from a JSON file.
    
    Args:
        filepath (str): The path to the questions JSON file.
    
    Returns:
        list: A list of category strings.
    """
    data = load_json_file(filepath)
    if "categories" in data:
        return data["categories"]
    return []


def load_high_scores(filepath="high_scores.json"):
    """
    Load high scores from a JSON file.
    
    Args:
        filepath (str): The path to the high scores JSON file.

    Returns:
        list: A list of high score dictionaries.
    """

    data = load_json_file(filepath)
    if isinstance(data, list):
        return data
    return []
    

def save_high_scores(high_scores, filepath="high_scores.json"):
    """
    Save high scores to a JSON file.
    
    Args:
        high_scores (list): A list of high score dictionaries to save.
        filepath (str): The path to the high scores JSON file.
    """
    save_json_file(filepath, high_scores)  


def add_high_score(player_name, score, total_questions, percentage, category, difficulty, time_taken, filepath="high_scores.json"):
    """
    Add a new high score entry and keep only the top 10.
    Rankings are determined first by score (descending),
    then by time taken (ascending) for ties.

    Args:
        player_name (str): Name of the player.
        score (int): Number of correct answers.
        total_questions (int): Total number of questions.
        percentage (float): Score percentage.
        category (str): Quiz category played.
        difficulty (str): Quiz difficulty played.
        time_taken (float): Total time taken in seconds.
        filepath (str): Path to the high scores JSON file.
    """
    from datetime import datetime

    high_scores = load_high_scores(filepath)

    new_entry = {
        "player_name": player_name,
        "score": score,
        "total_questions": total_questions,
        "percentage": percentage,
        "category": category,
        "difficulty": difficulty,
        "time_taken": time_taken,
        "date": datetime.now().isoformat()
    }

    high_scores.append(new_entry)

    # Sort by score (descending) and then by time taken (ascending) for ties
    high_scores.sort(key=lambda x: (-x["percentage"], x["time_taken"]))

    # Keep only the top 10 
    high_scores = high_scores[:10]

    save_high_scores(high_scores, filepath)

def load_history(filepath="history.json"):
    """
    Load quiz history from a JSON file.
    
    Args:
        filepath (str): The path to the history JSON file.

    Returns:
        list: A list of quiz history dictionaries.
    """

    data = load_json_file(filepath)
    if isinstance(data, list):
        return data
    return []

def save_history_entry(player_name, score, total_questions, percentage,
                       category, difficulty, time_taken, grade,
                       filepath="history.json"):
    """
    Add a new entry to the quiz history.

    Args:
        player_name (str): Name of the player.
        score (int): Number of correct answers.
        total_questions (int): Total number of questions.
        percentage (float): Score percentage.
        category (str): Quiz category played.
        difficulty (str): Quiz difficulty played.
        time_taken (float): Total time taken in seconds.
        grade (str): Letter grade achieved.
        filepath (str): Path to the history JSON file.
    """
    from datetime import datetime

    history = load_history(filepath)

    new_entry = {
        "player_name": player_name,
        "score": f"{score}/{total_questions}",
        "percentage": round(percentage, 2),
        "category": category,
        "difficulty": difficulty,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "time_taken": round(time_taken, 2),
        "grade": grade
    }

    history.append(new_entry)

    save_json_file(filepath, history)


def initialize_empty_files():
    """
    Create empty JSON files if they don't exist yet.
    Ensures high_scores.json and history.json are initialized as empty arrays.
    """
    if not os.path.exists("high_scores.json"):
        save_json_file("high_scores.json", [])

    if not os.path.exists("history.json"):
        save_json_file("history.json", [])