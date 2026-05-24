"""
Statistics Module

Calculates and displays player statistics based on quiz history.
Provides functions for:
- Computing overall player stats
- Computing per-category accuracy
- Displaying formatted statistics
"""

from utils.storage import load_history


def calculate_player_stats(player_name, filepath="history.json"):

    history = load_history(filepath)
    player_history = [entry for entry in history if entry.get("player_name", "") == player_name.lower()]


    if not player_history:
        return None
    
    total_quizzes = len(player_history)
    total_score_sum = sum(entry["perquestion"] for entry in player_history)
    average_score = total_score_sum / total_quizzes
    best_score = max(entry["perquestion"] for entry in player_history)


    #find favorite category(most played)
    category_counts = {}
    for entry in player_history:
        cat = entry["category"]
        category_counts[cat] = category_counts.get(cat, 0) + 1

    favorite_category = max(category_counts, key=category_counts.get) 

    # Calculate accuracy per category
    category_accuracy = calculate_category_accuracy(player_history)

    stats = {
        "player_name": player_name,
        "total_quizzes": total_quizzes,
        "average_score": round(average_score, 2),
        "best_score": round(best_score, 2),
        "favorite_category": favorite_category,
        "category_accuracy": category_accuracy
    }

    return stats


def calculate_category_accuracy(player_history):
    category_scores = {}
    category_counts = {}

    for entry in player_history:
        category = entry["category"]
        score = entry["perquestion"]

        if category not in category_scores:
            category_scores[category] = 0
            category_counts[category] = 0

        category_scores[category] += percentage
        category_counts[category] += 1

    # Calculate average per category
    category_accuracy = {}
    for category in category_scores:
        category_accuracy[category] = round(
            category_scores[category] / category_counts[category], 2
        )

    return category_accuracy


def display_stats(stats):
    if stats is None:
        print("\n" + "=" * 60)
        print("  NO STATISTICS FOUND")
        print("  Complete at least one quiz to see your statistics.")
        print("=" * 60)
        return

    print("\n" + "=" * 60)
    print(f"  PLAYER STATISTICS: {stats['player_name'].upper()}")
    print("=" * 60)
    print(f"  Total Quizzes Taken    : {stats['total_quizzes']}")
    print(f"  Average Score          : {stats['average_score']:.2f}%")
    print(f"  Best Score             : {stats['best_score']:.2f}%")
    print(f"  Favorite Category      : {stats['favorite_category']}")
    print("-" * 60)
    print("  ACCURACY BY CATEGORY:")
    for category, accuracy in stats["category_accuracy"].items():
        bar_length = int(accuracy / 5)  # Bar up to 20 characters for 100%
        bar = "#" * bar_length
        print(f"    {category:<20} : {accuracy:>6.2f}%  {bar}")
    print("=" * 60)