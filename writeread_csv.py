import csv
from datetime import datetime

def read_sort_csv():
    with open("SchedulingToDos.csv", mode="r", newline='', encoding="utf-8") as file:
        reader = list(csv.reader(file))
        header=  reader.pop(0)
        rows = sorted(
            reader,
            key=lambda x: datetime.strptime(x[8].strip(), "%d %b %H:%M")
        )    
    return header, rows


def write_csv(filename, rows):
    if not rows:
        return

    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "name",
                "email",
                "start_time",
                "end_time",
                "meeting_uuid",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)