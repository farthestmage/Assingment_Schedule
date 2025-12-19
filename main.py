import asyncio
from writeread_csv import read_sort_csv
from task import process_candidate_reminder

async def main():
    header, rows = read_sort_csv()

    for row in rows:
        result = await process_candidate_reminder(row)
        print(result)

if __name__ == "__main__":
    asyncio.run(main())
