#['FB', 'Sheryl', 'sundar@google.com', 'Chetan', 'chetan@weekday.works', '9920264452', 'Round1: <calendly_link>\nRound2: <calendly_link>\nRound 3: <calendly_link>', 'Round2', '2 Nov 19:11']


def parse_interview_round(round_str: str) -> int:
    # "Round2" → 2
    return int(round_str.replace("Round", "").strip())

from datetime import datetime

def parse_added_on(date_str: str) -> datetime:
    # "2 Nov 19:11" → datetime(2025, 11, 2, 19, 11)
    return datetime.strptime(
        f"{date_str} 2025",
        "%d %b %H:%M %Y"
    )
