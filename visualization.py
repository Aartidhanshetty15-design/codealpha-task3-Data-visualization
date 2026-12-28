# Task 3: Data Visualization
# Dataset: Student Performance (practice dataset)

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

script_dir = Path(__file__).resolve().parent
df = pd.read_csv(script_dir / "student_performance.csv")

# 1. Bar chart: average final score by result category
plt.figure()
average_scores = df.groupby("Result")["Final_Score"].mean()
average_scores.plot(kind="bar", title="Average Final Score by Result",
                    xlabel="Result", ylabel="Average Final Score")
plt.tight_layout()
plt.savefig(script_dir / "average_score_by_result.png")

# 2. Scatter plot: study hours vs final score
plt.figure()
plt.scatter(df["Study_Hours"], df["Final_Score"])
plt.title("Study Hours vs Final Score")
plt.xlabel("Study Hours")
plt.ylabel("Final Score")
plt.grid(True)
plt.tight_layout()
plt.savefig(script_dir / "study_hours_vs_score.png")

# 3. Histogram: distribution of final scores
plt.figure()
plt.hist(df["Final_Score"], bins=6, edgecolor="black")
plt.title("Distribution of Final Scores")
plt.xlabel("Final Score")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig(script_dir / "final_score_distribution.png")
plt.close("all")

print("All three charts saved as PNG files.")
