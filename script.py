import os
import random
import subprocess
from datetime import datetime, timedelta

# Start date: May 15, 2024 | End date: Today
start_date = datetime(2024, 5, 15)
end_date = datetime.now()

# Probability of committing on a given weekday (e.g., 0.65 = ~3 to 4 days a week)
commit_probability = 0.65

current_date = start_date

while current_date <= end_date:
    # 0 = Monday, 4 = Friday (skip 5 = Saturday, 6 = Sunday)
    if current_date.weekday() < 5:
        # Randomly decide whether to commit on this weekday
        if random.random() < commit_probability:
            # Make between 1 and 4 commits on active days
            num_commits = random.randint(1, 4)

            for _ in range(num_commits):
                # Randomize the timestamp during typical work hours (9 AM to 6 PM)
                commit_time = current_date.replace(
                    hour=random.randint(9, 18),
                    minute=random.randint(0, 59),
                    second=random.randint(0, 59),
                )
                formatted_date = commit_time.strftime("%Y-%m-%dT%H:%M:%S")

                with open("activity.txt", "a") as f:
                    f.write(f"Commit for {formatted_date}\n")

                subprocess.run(["git", "add", "activity.txt"], check=True)

                # Set both author and committer dates cleanly across OS platforms
                env = os.environ.copy()
                env["GIT_AUTHOR_DATE"] = formatted_date
                env["GIT_COMMITTER_DATE"] = formatted_date

                subprocess.run(
                    ["git", "commit", "-m", f"Update {formatted_date}"],
                    env=env,
                    check=True,
                )

    current_date += timedelta(days=1)

# Push all generated commits at once
subprocess.run(["git", "push", "origin", "main"], check=True)