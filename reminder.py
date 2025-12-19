from datetime import datetime, timedelta
from ping import send_email, send_sms, send_whatsapp, make_call
from check_status import check_status

def hours_since(started_at: datetime) -> float:
    return (datetime.utcnow() - started_at).total_seconds() / 3600

def is_expired(started_at: datetime) -> bool:
    return hours_since(started_at) > 24

async def reminder_workflow(
    email: str,
    phone: str,
    interview_round: int,
    started_at: datetime
):
    # ---- Global termination checks ----
    if is_expired(started_at):
        print("❌ Expired (>24h)")
        return "EXPIRED"

    if check_status(email)[0]:
        print("✅ Meeting scheduled, stopping reminders")
        return "COMPLETED"

    elapsed = hours_since(started_at)

    # ---- Step 1: Immediately ----
    if elapsed < 2:
        await send_email(email)
        return "STEP_1_SENT"

    # ---- Step 2: +2 hours ----
    if 2 <= elapsed < 3:
        await send_email(email)
        await send_whatsapp(phone)
        return "STEP_2_SENT"

    # ---- Step 3: +3 hours ----
    if elapsed >= 3:
        await send_email(email)
        await send_whatsapp(phone)
        await send_sms(phone)

        # ---- Call only for interview round 3 ----
        if interview_round == 3:
            await make_call(phone)

        return "STEP_3_SENT"
