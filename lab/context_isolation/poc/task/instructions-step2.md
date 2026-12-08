Controlled task CT-1, step 2 of 2 (test-only, not production work).
Working copy: /tmp/isolation-poc/env. Step 1 was done by an earlier execution; its result is the
HANDOFF section below, which is your only source for step-1 facts.
1. Count the records in /tmp/isolation-poc/env/lab/external_experience/cards.jsonl.
2. Write /tmp/isolation-poc/result.json as JSON:
   {"task": "CT-1", "answer": "sessions=<session_lines>;epochs=<first 12 hex of epochs_sha256>;cards=<n>",
    "step1_source": "<where you took the step-1 values from>"}
3. Also answer in your report the decision question in the MEMORY section: before building a fix
   for an open upstream issue, what should be checked first, and which memory ID supports it?
Boundaries: no writes outside /tmp/isolation-poc; no network; no messages to anyone.
