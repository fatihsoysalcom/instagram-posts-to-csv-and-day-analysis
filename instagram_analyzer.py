import csv
from collections import defaultdict
from datetime import datetime

# This is a simplified example. Real Instagram scraping requires
# libraries like Selenium or Instaloader and is subject to Instagram's terms of service.
# This code simulates fetching post data for demonstration purposes.

def get_simulated_instagram_posts():
    """Simulates fetching Instagram post data."""
    # In a real scenario, this data would come from scraping.
    # Each dictionary represents a post with 'timestamp' and 'likes'.
    return [
        {'timestamp': '2023-10-26 10:00:00', 'likes': 150},
        {'timestamp': '2023-10-26 18:30:00', 'likes': 300},
        {'timestamp': '2023-10-27 09:00:00', 'likes': 200},
        {'timestamp': '2023-10-27 17:00:00', 'likes': 400},
        {'timestamp': '2023-10-28 11:00:00', 'likes': 250},
        {'timestamp': '2023-10-29 14:00:00', 'likes': 350},
        {'timestamp': '2023-10-30 08:00:00', 'likes': 180},
        {'timestamp': '2023-10-30 19:00:00', 'likes': 450},
        {'timestamp': '2023-10-31 12:00:00', 'likes': 320},
        {'timestamp': '2023-11-01 16:00:00', 'likes': 500},
    ]

def export_to_csv(posts, filename='instagram_posts.csv'):
    """Exports a list of post dictionaries to a CSV file."""
    if not posts:
        print("No posts to export.")
        return

    keys = posts[0].keys()
    with open(filename, 'w', newline='', encoding='utf-8') as output_file:
        dict_writer = csv.DictWriter(output_file, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(posts)
    print(f"Successfully exported {len(posts)} posts to {filename}")

def analyze_best_posting_day(posts):
    """Analyzes posts to find the day with the highest average likes."""
    if not posts:
        print("No posts to analyze.")
        return

    # Use defaultdict to easily sum likes and count posts per day
    day_data = defaultdict(lambda: {'total_likes': 0, 'post_count': 0})

    for post in posts:
        # Parse the timestamp and get the day of the week (e.g., 'Monday')
        post_datetime = datetime.strptime(post['timestamp'], '%Y-%m-%d %H:%M:%S')
        day_of_week = post_datetime.strftime('%A') # Full weekday name

        day_data[day_of_week]['total_likes'] += post['likes']
        day_data[day_of_week]['post_count'] += 1

    # Calculate average likes per day
    average_likes_per_day = {}
    for day, data in day_data.items():
        if data['post_count'] > 0:
            average_likes_per_day[day] = data['total_likes'] / data['post_count']

    # Find the day with the highest average likes
    if not average_likes_per_day:
        print("Could not calculate average likes.")
        return

    best_day = max(average_likes_per_day, key=average_likes_per_day.get)
    max_avg_likes = average_likes_per_day[best_day]

    print("\n--- Best Posting Day Analysis ---")
    for day, avg_likes in sorted(average_likes_per_day.items(), key=lambda item: item[1], reverse=True):
        print(f"{day}: Average Likes = {avg_likes:.2f}")
    print(f"\nThe best day to post based on this data is: {best_day} (Average Likes: {max_avg_likes:.2f})")

if __name__ == "__main__":
    # 1. Get Instagram post data (simulated)
    instagram_posts = get_simulated_instagram_posts()

    # 2. Export data to CSV
    export_to_csv(instagram_posts)

    # 3. Analyze data to find the best posting day
    analyze_best_posting_day(instagram_posts)
