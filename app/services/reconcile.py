from app.data_loader import crm_events, calendar_events
from app.utils.matcher import match_score

def resolve_field(val1, val2):
    if not val1:
        return {"value": val2, "conflict": False}
    if not val2:
        return {"value": val1, "conflict": False}

    return {
        "value": val1,
        "conflict": val1 != val2,
        "other": val2 if val1 != val2 else None
    }

# def build_record(crm, cal, score):
#     return {
#         "id": f"{crm.get('id', 'crm')}-{cal.get('id', 'cal')}",
#         "match_score": score,
#         "title": resolve_field(
#            crm.get("subject")  if crm else None,
#            crm.get("meeting_date") if cal else None
#         ),
#         "time": resolve_field(
#             crm.get("date") if crm else None,
#             cal.get("startTime") if cal else None
#         ),
#         "location": resolve_field(
#             crm.get("location") if crm else None,
#             cal.get("location") if cal else None
#         ),
#         "sources": {
#             "crm": crm,
#             "calendar": cal
#         }
#     }
def get_status(crm, cal):
    if crm and cal:
        return "matched"
    elif crm and not cal:
        return "crm_only"
    elif cal and not crm:
        return "calendar_only"
    return "unknown"

def build_record(crm, cal, score):
    crm_id = crm.get("crm_id") if crm else "crm"
    cal_id = cal.get("event_id") if cal else "cal"

    return {
        "id": f"{crm_id}-{cal_id}",
        "match_score": score,

        "title": resolve_field(
            crm.get("subject") if crm else None,
            cal.get("title") if cal else None
        ),

        "time": resolve_field(
            crm.get("meeting_date") if crm else None,
            cal.get("start_time") if cal else None
        ),

        "location": resolve_field(
            crm.get("location") if crm else None,
            cal.get("location") if cal else None
        ),

        "status": get_status(crm, cal),

        "sources": {
            "crm": crm,
            "calendar": cal
        }
    }
    crm_id = crm.get("crm_id") if crm else "crm"
    cal_id = cal.get("event_id") if cal else "cal"

    return {
        "id": f"{crm_id}-{cal_id}",
        "match_score": score,

        "title": resolve_field(
            crm.get("subject") if crm else None,
            cal.get("title") if cal else None
        ),

        "time": resolve_field(
            crm.get("meeting_date") if crm else None,
            cal.get("start_time") if cal else None
        ),

        "location": resolve_field(
            crm.get("location") if crm else None,
            cal.get("location") if cal else None
        ),

        "status": get_status(crm, cal),

        "sources": {
            "crm": crm,
            "calendar": cal
        }
    }

def reconcile_events():
    used_calendar = set()
    unified = []

    for crm in crm_events:
        best_match = None
        best_score = 0
        best_idx = -1

        for idx, cal in enumerate(calendar_events):
            if idx in used_calendar:
                continue

            score = match_score(crm, cal)

            if score > best_score:
                best_score = score
                best_match = cal
                best_idx = idx

        if best_score > 60: 
            used_calendar.add(best_idx)
            unified.append(build_record(crm, best_match, best_score))
        else:
            unified.append(build_record(crm, None, 0))

    for idx, cal in enumerate(calendar_events):
        if idx not in used_calendar:
            unified.append(build_record(None, cal, 0))

    return unified
