from check_status import check_status
from datetime import datetime
from writeread_csv import write_csv

interview= check_status()[1]


def sort_by_time(interviews):
    return sorted(
        interviews,
        key=lambda x: datetime.fromisoformat(
            x["start_time"].replace("Z", "+00:00")
        )
    )

def split_ram_shyam(interviews):
    ram = []
    shyam = []

    for idx, interview in enumerate(interviews):
        row = {
            "name": interview["name"],
            "email": interview["email"],
            "start_time": interview["start_time"],
            "end_time": interview["end_time"],
            "meeting_uuid": interview["uuid"],
        }

        if idx % 2 == 0:
            ram.append(row)
        else:
            shyam.append(row)

    return ram, shyam


def generate_ram_shyam_csv(interviews):
    interviews = sort_by_time(interviews)

    ram, shyam = split_ram_shyam(interviews)

    write_csv("ramTodo.csv", ram)
    write_csv("shyamTodo.csv", shyam)

    print("✅ ramTodo.csv and shyamTodo.csv created")

if __name__ == "__main__":
    generate_ram_shyam_csv(interview)