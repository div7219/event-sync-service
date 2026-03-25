# Event Sync Service

## Overview

This project implements an **Event Sync Service** that reconciles meeting data from two different sources:

* **CRM System** (structured client meeting records)
* **Calendar System** (calendar events with time, attendees, and location)

Since both systems represent the same real-world meetings but lack a shared identifier, this service performs **intelligent matching and reconciliation** to produce a unified meeting view.

---

## Features

* Ingests data from CRM and Calendar JSON sources
* Matches events using **fuzzy logic and heuristic scoring**
* Generates a **unified meeting list**
* Detects and surfaces **data conflicts between sources**
* Provides a REST API to access reconciled meetings
* Simple frontend-ready response structure

---

## Approach

### 1. Data Ingestion

Both datasets are loaded from:

```
/data/crm_events.json
/data/calendar_events.json
```

---

### 2. Matching Strategy

Since there is no common ID across systems, matching is performed using a **weighted scoring system**:

| Field    | Method                | Weight |
| -------- | --------------------- | ------ |
| Title    | Fuzzy string matching | 50%    |
| Location | Fuzzy string matching | 20%    |
| Date     | Exact/partial match   | 30%    |

* Fuzzy matching is implemented using `RapidFuzz`
* Best match above a threshold (e.g., 60) is selected
* Each calendar event is matched only once

---

### 3. Conflict Detection

For matched records, field-level conflicts are identified:

Example:

```
"conflicts": {
  "location": {
    "crm": "HQ - Conference Room B",
    "calendar": "Zoom",
    "conflict": true
  }
}
```

This ensures transparency instead of overwriting data.

---

### 4. Output Format

Each reconciled meeting includes:

* Match status (`matched`, `crm_only`, `calendar_only`)
* Match score
* Source data from both systems
* Conflict information (if applicable)

---

## API

### GET /sync

Returns the reconciled meeting list.

#### Sample Response

```
[
  {
    "id": "CRM-1001-CAL-A1",
    "match_score": 87.5,
    "status": "matched",
    "sources": {
      "crm": {...},
      "calendar": {...}
    },
    "conflicts": {...}
  }
]
```

---

## Running the Project

### Option 1: Local

```
pip install -r requirements.txt
uvicorn app.main:app --reload
```

---

### Option 2: Docker

```
docker build -t event-sync .
docker run -p 8000:8000 event-sync
```

---

## Edge Cases Handled

* Missing fields (`null`, empty values)
* Inconsistent date formats:

  * `2025-03-10`
  * `03-15/2025`
  * ISO timestamps with timezone (`Z`)
* Duplicate or near-duplicate records
* Partial matches (same client, different titles)
* Timezone inconsistencies (handled via normalization / fallback comparison)

---

## Trade-offs

* Used **rule-based matching** instead of ML due to time constraints
* Used **string-based date comparison** instead of full timezone normalization for robustness
* Matching threshold tuned heuristically (not learned)

---

## AI Assistance & Usage Transparency

AI tools (ChatGPT and Claude) were used selectively during development as a productivity aid.

### Where AI helped:

* Brainstorming reconciliation strategies (fuzzy matching, scoring logic)
* Identifying edge cases (timezone issues, malformed data)
* Debugging runtime issues (datetime mismatches, null handling)
* Improving structure of the solution

### Where I made final decisions:

* Designed the matching algorithm and scoring weights
* Implemented conflict detection logic
* Structured backend API and response format
* Chose trade-offs between accuracy and simplicity

All AI suggestions were reviewed, tested, and adapted before inclusion.

---

## Future Improvements

Given more time, I would:

* Implement **ML-based entity matching** (embedding similarity instead of rules)
* Build a **frontend UI for conflict resolution**
* Add **incremental sync instead of batch processing**
* Improve date normalization with timezone-aware parsing
* Introduce confidence scoring and explainability

---

## Time Spent

Approximately **3.5–4 hours**

---

## Final Notes

This solution focuses on **correctness, clarity, and handling real-world messy data**, rather than over-engineering.
Special attention was given to making the system **explainable and debuggable**, which is critical in reconciliation workflows.

---
