[English](exercise.md) | [🇧🇷 Português (Brasil)](exercise.pt-BR.md)

# Recover a draft after a timeout

A Python workshop needs one draft per workshop ID. The service loses its connection before acknowledging a write for OF-17, room 12. The automation can read the schedule, check existing drafts and create missing ones. Only a person can edit, approve or publish. What should happen on retry?

1. The same text exists.
2. A successful lookup finds nothing.
3. The saved text says room 14.
4. The lookup times out again.

<details>
<summary>Walk through the recovery</summary>

Reuse the matching draft. Create once after confirmed absence. Preserve room 14 and escalate the discrepancy. On timeout, keep the state unknown, log the attempt and bound retries before asking for help. Treating silence as absence risks duplicates. Repeating a successful operation without changing its effect is called idempotence.

</details>

Run `python3 examples/drafts.py` from the root. Expect recovered, created and review. The first response is deliberately discarded. Memory vanishes on exit. Concurrent writers need atomic storage with a unique workshop key. Check the saved text, record count and action log even when the tool reports success. How would you simulate case four?

[Back](README.md)
