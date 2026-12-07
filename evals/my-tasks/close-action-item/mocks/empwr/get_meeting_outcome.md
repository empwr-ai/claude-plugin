---
type: fixed
expect:
  organizationId: 900001
  meetingId: "number"
---

{
  "url": "https://app.empwr.ai/o/900001/meeting/5110",
  "dataRemovedByRetention": false,
  "meetingOutcome": {
    "meetingId": 5110,
    "organizationId": 900001,
    "title": "1:1 Sam / Priya",
    "startTime": "2026-11-18T13:00:00.000-08:00",
    "endTime": "2026-11-18T13:30:00.000-08:00",
    "attendees": [
      {
        "name": "Sam Rivera",
        "email": "sam.rivera@example.com"
      },
      {
        "name": "Priya Nair",
        "email": "priya.nair@example.com"
      },
      {
        "name": "Jordan Lee",
        "email": "jordan.lee@example.com"
      }
    ],
    "topics": [],
    "summary": {
      "type": "concise",
      "sections": [
        {
          "topics": [],
          "text": "Weekly one-on-one.",
          "insight": ""
        }
      ]
    },
    "decisions": [],
    "actionItems": [
      {
        "id": 6112,
        "text": "Finish the Q3 budget review for Apollo Billing",
        "insight": "",
        "assignee": {
          "name": "Sam Rivera",
          "email": "sam.rivera@example.com"
        },
        "tasks": []
      },
      {
        "id": 6110,
        "text": "Follow up with finance on Q3 budget numbers",
        "insight": "",
        "assignee": {
          "name": "Sam Rivera",
          "email": "sam.rivera@example.com"
        },
        "tasks": [
          {
            "id": 9061,
            "displayId": "EMP-2061"
          }
        ]
      }
    ],
    "risks": [],
    "issues": [],
    "openQuestions": [],
    "projects": [
      {
        "id": 7102,
        "organizationId": 900001,
        "name": "Apollo Billing Migration"
      }
    ]
  }
}
