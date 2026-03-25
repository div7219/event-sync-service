from rapidfuzz import fuzz
from datetime import datetime
import pytz
from dateutil import parser

def normalize_crm_datetime(crm):
    try:
        dt = datetime.strptime(crm.get("meeting_date"), "%Y-%m-%d %H:%M:%S")
        return pytz.timezone("Asia/Kolkata").localize(dt)  # convert to aware
    except:
        return None

# def normalize_cal_datetime(cal):
#     try:
#         return datetime.fromisoformat(cal.get("start_time"))
#     except:
#         return None
def normalize_cal_datetime(cal):
    try:
        return parser.parse(cal.get("start_time"))
    except:
        return None

def match_score(crm, cal):
    crm_dt = normalize_crm_datetime(crm)
    cal_dt = normalize_cal_datetime(cal)

    time_score = 0
    if crm_dt and cal_dt:
        diff = abs((crm_dt - cal_dt).total_seconds()) / 60
        if diff <= 60:
            time_score = 100

    title_score = fuzz.ratio(
        (crm.get("subject") or "").lower(),
        (cal.get("title") or "").lower()
    )

    return max(time_score, title_score)