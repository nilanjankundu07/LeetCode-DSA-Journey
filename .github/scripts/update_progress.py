
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"

TOPIC_FOLDERS = {
    "Arrays": "01-Arrays",
    "Strings": "02-Strings",
    "HashMap": "03-HashMap",
    "Two Pointers": "04-Two-Pointers",
    "Binary Search": "05-Binary-Search",
    "Linked List": "06-Linked-List",
    "Stack & Queue": "07-Stack-Queue",
    "Recursion": "08-Recursion",
    "Trees": "09-Trees",
    "Graphs": "10-Graphs",
    "Dynamic Programming": "11-Dynamic-Programming",
}

# Add difficulty metadata to solution filenames later if needed.
# For now, count actual Python solution files.
total = 0
topic_counts = {}

for topic, folder in TOPIC_FOLDERS.items():
    folder_path = ROOT / folder

    files = (
        list(folder_path.glob("*.py"))
        if folder_path.exists()
        else []
    )

    topic_counts[topic] = len(files)
    total += len(files)

# Difficulty counts are initially placeholders because
# filenames alone do not reliably identify difficulty.
easy = 0
medium = 0
hard = 0

dashboard = [
    "## 📊 LeetCode Progress Dashboard",
    "",
    "<!-- AUTO-PROGRESS-START -->",
    "",
    "| Metric | Progress |",
    "|:---|:---|",
    f"| Total Problems Solved | {total} |",
    f"| Easy | {easy} |",
    f"| Medium | {medium} |",
    f"| Hard | {hard} |",
    "",
    "### 📚 Topic-wise Progress",
    "",
    "| Topic | Problems Solved |",
    "|:---|:---:|",
]

for topic, count in topic_counts.items():
    dashboard.append(f"| {topic} | {count} |")

dashboard.extend([
    "",
    "<!-- AUTO-PROGRESS-END -->"
])

readme_content = README.read_text(encoding="utf-8")

pattern = re.compile(
    r"<!-- AUTO-PROGRESS-START -->.*?<!-- AUTO-PROGRESS-END -->",
    re.DOTALL
)

replacement = "\n".join(dashboard[2:])

if not pattern.search(readme_content):
    raise ValueError("Progress dashboard markers not found in README.md")

updated_content = pattern.sub(
    lambda match: replacement,
    readme_content,
    count=1
)

README.write_text(updated_content, encoding="utf-8")

print("LeetCode progress dashboard updated successfully!")
print(f"Total Python solutions: {total}")
