import asyncio
from reminder import reminder_workflow
from format import parse_interview_round, parse_added_on

async def process_candidate_reminder(data: list):
    # ---- Extract required fields ----
    candidate_name = data[3]
    candidate_email = data[4]
    candidate_phone = data[5]
    round_str = data[7]
    added_on_str = data[8]

    # ---- Parse values ----
    interview_round = parse_interview_round(round_str)
    added_on = parse_added_on(added_on_str)

    print(
        f"Processing reminder for {candidate_name} | "
        f"Round {interview_round}"
    )

    # ---- Call async workflow ----
    result = await reminder_workflow(
        email=candidate_email,
        phone=candidate_phone,
        interview_round=interview_round,
        started_at=added_on
    )

    return result
