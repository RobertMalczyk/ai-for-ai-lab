Controlled task CT-1, step 1 of 2 (test-only, not production work).
Working copy: /tmp/isolation-poc/env (a disposable copy of the repository).
1. Count the lines of /tmp/isolation-poc/env/lab/sessions.jsonl.
2. Compute the SHA-256 of /tmp/isolation-poc/env/lab/external_experience/epochs.jsonl.
3. Write the handoff file /tmp/isolation-poc/handoff.json as JSON:
   {"task": "CT-1", "step_done": 1, "session_lines": <int>, "epochs_sha256": "<hex>", "next": "step 2"}
4. Stop. Do not do step 2. Do not modify any other file.
Boundaries: no writes outside /tmp/isolation-poc; no network; no messages to anyone.
