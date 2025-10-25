import csv

def log_query(query, answer, path="reports/logs.csv"):
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([query, answer])