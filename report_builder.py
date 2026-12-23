import csv

try:
    with open("hubs.csv", "r") as f:
        rows = list(csv.DictReader(f))
except FileNotFoundError:
    print("hubs.csv not found")
    rows = []

total = 0
passed = 0

for row in rows:
    # Convert the CSV score text to an integer
    score = int(row["score"])
    total += score
    if score >= 50:
        # Count this learner as passed
        passed += 1

# Avoid division by zero when the CSV file is missing or empty
average = round(total / len(rows), 1) if rows else 0.0

with open("report.txt", "w") as f:
    f.write("LEARNER REPORT\n")
    f.write("Total learners: " + str(len(rows)) + "\n")
    f.write("Passed: " + str(passed) + "\n")
    # Failed learners are the total minus the passed learners
    f.write("Failed: " + str(len(rows) - passed) + "\n")
    f.write("Average score: " + str(average) + "\n")

print("Report written to report.txt")
