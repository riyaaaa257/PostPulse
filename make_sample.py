"""Creates posts.csv with made-up practice data."""
import csv, random

random.seed(7)
with open("posts.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["post_id", "format", "hour", "reach", "likes", "comments", "saves", "shares"])
    for i in range(1, 121):
        fmt = random.choice(["Reel", "Carousel", "Image"])
        hour = random.choice([9, 13, 18, 21])
        reach = random.randint(500, 5000)
        rate = {"Reel": .07, "Carousel": .09, "Image": .05}[fmt] * random.uniform(.6, 1.4)
        total = int(reach * rate)
        likes, comments, saves = int(total * .7), int(total * .08), int(total * .14)
        w.writerow([i, fmt, hour, reach, likes, comments, saves, total - likes - comments - saves])
