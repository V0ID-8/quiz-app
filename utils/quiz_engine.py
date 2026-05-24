"""
Quiz Engine Module

Core module that handles the quiz flow:
- Filtering and selecting questions based on user preferences
- Running the timed quiz loop
- Checking answers and tracking scores
- Calculating final results and grades
- Displaying results screen
"""


import random
import time
from datetime import datetime

from utils.timer import Timer_input, timed_input
from utils.storage import load_questions


def filter_questions(questions, category=None, difficulty=None):
    filtered = questions

    if category and category != "All Categories":
        filtered = [q for q in filtered if q["category"] == category]

    if difficulty and difficulty != "All Difficulties":
        filtered = [q for q in filtered if q["difficulty"].lower() == difficulty.lower()]

    return filtered

def select_questions(qustions_pool, num_questions):
    if len(qustions_pool) <= num_questions:
        return random.sample(qustions_pool, len(qustions_pool))
    return random.sample(qustions_pool, num_questions)


def displat_question(question_data, question_number, total_questions):
    print("\n" + "=" * 60)
    print(f"  QUESTION {question_number} of {total_questions}")
    print(f"  Category: {question_data['category']}  |  Difficulty: {question_data['difficulty'].upper()}")
    print("-" * 60)
    print(f"  {question_data['question']}")
    print("-" * 60)

    for key in ["A", "B", "C", "D"]:
        print(f"    {key}) {question_data['choices'][key]}")

    print("-" * 60)


def get_valid_answer():
    print("  Timer: 20 seconds remaining...")
    start_time = time.time()
    user_input = timed_input("  Your answer (A/B/C/D): ", timeout=20)
    end_time = time.time()
    time_taken = end_time - start_time

    if user_input is None:
        return None, time_taken

    # Clean and validate input
    user_input = user_input.strip().upper()

    if user_input in ["A", "B", "C", "D"]:
        return user_input, time_taken

    # If invalid, keep asking (but timer already consumed)
    # Give one more chance with remaining time
    print("  Invalid input. Please enter A, B, C, or D.")
    user_input = input("  Your answer (A/B/C/D): ").strip().upper()

    if user_input in ["A", "B", "C", "D"]:
        return user_input, time_taken

    return None, time_taken

    user_input = user_input.strip().upper()
    if user_input in ["A", "B", "C", "D"]:
        return user_input, time_taken
    
    # If invalid, keep asking (but timer already consumed)
    # Give one more chance with remaining time
    print("  Invalid input. Please enter A, B, C, or D.")
    user_input = input("  Your answer (A/B/C/D): ").strip().upper()

    if user_input in ["A", "B", "C", "D"]:
        return user_input, time_taken

    return None, time_taken


def check_answer(user_answer, correct_answer):
    if user_answer is None:
        return False
    return user_answer == correct_answer


def calculate_grade(score_percentage):
    if score_percentage >= 90:
        return "A"
    elif score_percentage >= 80:
        return "B"
    elif score_percentage >= 70:
        return "C"
    elif score_percentage >= 60:
        return "D"
    else:
        return "F"
    
def calculate_bonus(time_per_question, total_questions):
    if time_per_question < 5:
        return 2
    elif time_per_question < 10:
        return 1
    else:
        return 0
    

def run_quiz(questions, player_name, category, difficulty):
    total_questions = len(questions)
    score = 0
    results = []
    quiz_start_time = time.time()

    print("\n" + "=" * 60)
    print(f"  QUIZ STARTED - Good luck, {player_name}!")
    print(f"  Category: {category}  |  Difficulty: {difficulty}")
    print(f"  Total Questions: {total_questions}")
    print("=" * 60)

    for i, question in enumerate(questions, 1):
        display_question(question, i, total_questions)

        user_answer, time_taken = get_valid_answer()

        correct_answer = question["correct_answer"]
        is_correct = check_answer(user_answer, correct_answer)

        if user_answer is None:
            print("\n  TIME'S UP! Question marked as wrong.")
        elif is_correct:
            print(f"\n  CORRECT! Well done!")
            score += 1
        else:
            print(f"\n  WRONG! The correct answer was {correct_answer}.")

        # Store result for this question
        question_result = {
            "question": question["question"],
            "user_answer": user_answer if user_answer else "No Answer (Time Expired)",
            "correct_answer": correct_answer,
            "is_correct": is_correct,
            "time_taken": round(time_taken, 2)
        }
        results.append(question_result)

        # Brief pause before next question (unless it's the last one)
        if i < total_questions:
            print("\n  Preparing next question...")
            time.sleep(1)

    quiz_end_time = time.time()
    total_time = quiz_end_time - quiz_start_time
    avg_time_per_question = total_time / total_questions

    # Calculate score and grade
    percentage = (score / total_questions) * 100
    bonus = calculate_bonus(avg_time_per_question, total_questions)
    final_score = min(score + bonus, total_questions)  # Cap at total questions
    final_percentage = (final_score / total_questions) * 100
    grade = calculate_grade(percentage)

    # Build results dictionary
    quiz_results = {
        "player_name": player_name,
        "category": category,
        "difficulty": difficulty,
        "total_questions": total_questions,
        "correct_answers": score,
        "bonus_points": bonus,
        "final_score": final_score,
        "percentage": round(percentage, 2),
        "final_percentage": round(final_percentage, 2),
        "grade": grade,
        "total_time": round(total_time, 2),
        "avg_time_per_question": round(avg_time_per_question, 2),
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "results": results
    }

    return quiz_results


def display_results(quiz_results):
    """
    Display the final quiz results screen.

    Args:
        quiz_results (dict): Quiz results dictionary from run_quiz.
    """
    print("\n" + "=" * 60)
    print("  QUIZ COMPLETE!")
    print("=" * 60)
    print(f"  Player            : {quiz_results['player_name']}")
    print(f"  Category          : {quiz_results['category']}")
    print(f"  Difficulty        : {quiz_results['difficulty']}")
    print(f"  Correct Answers   : {quiz_results['correct_answers']} out of {quiz_results['total_questions']}")
    print(f"  Percentage        : {quiz_results['percentage']:.2f}%")

    if quiz_results['bonus_points'] > 0:
        print(f"  Bonus Points      : +{quiz_results['bonus_points']} (fast answers!)")
        print(f"  Final Score       : {quiz_results['final_score']} out of {quiz_results['total_questions']}")

    print(f"  Grade             : {quiz_results['grade']}")
    print(f"  Total Time        : {quiz_results['total_time']:.2f} seconds")
    print(f"  Avg Time/Question : {quiz_results['avg_time_per_question']:.2f} seconds")
    print("-" * 60)
    print("  QUESTION SUMMARY:")
    print("-" * 60)

    for i, result in enumerate(quiz_results["results"], 1):
        status = "CORRECT" if result["is_correct"] else "WRONG"
        print(f"  Q{i}: [{status}] {result['question'][:50]}...")
        if not result["is_correct"]:
            print(f"       Your answer: {result['user_answer']} | Correct: {result['correct_answer']}")

    print("=" * 60)