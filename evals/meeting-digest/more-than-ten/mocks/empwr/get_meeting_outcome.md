---
type: fixed
expect:
  organizationId: 900001
  meetingId: "number"
---

{
  "url": "https://app.empwr.ai/o/900001/meeting/{{input.meetingId}}",
  "dataRemovedByRetention": false,
  "meetingOutcome": {
    "meetingId": "{{input.meetingId}}",
    "organizationId": 900001,
    "title": "Product Review",
    "summary": {
      "type": "concise",
      "sections": [
        {
          "topics": [],
          "text": "Reviewed the feature's latest designs.",
          "insight": ""
        }
      ]
    },
    "decisions": [
      {
        "text": "Proceed with the current design.",
        "insight": ""
      }
    ],
    "actionItems": [],
    "risks": [],
    "issues": [],
    "openQuestions": [
      {
        "text": "Does the feature need a settings toggle?",
        "insight": ""
      }
    ]
  }
}
