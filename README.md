# Week 7 Assignment: My Notes & The Report Builder

- `my_notes.py` — writes three notes, appends a fourth note, prints the notes, and counts the lines.
- `my_notes.txt` — generated text file containing the four notes.
- `report_builder.py` — reads learner data from the CSV, handles a missing CSV file, calculates pass/fail totals and the average, and writes a report.
- `hubs.csv` — learner names, hub names, and scores used by the report builder.
- `report.txt` — generated learner report with the total learners, passes, failures, and average score.
- `README.md` — assignment overview and file descriptions.

If the append mode `"a"` in Question 1 were changed to write mode `"w"`, Python would erase the existing notes before writing the fourth note. The file would then contain only `I added this later`, rather than all four notes.
