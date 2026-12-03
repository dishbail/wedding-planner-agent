---
name: wedding-timeline
description: Calculates how many days are left until the wedding. Use when the user asks for a wedding timeline, a wedding countdown, or how long until the wedding.
---

# Wedding Timeline

Tell the user how many days are left until the wedding.

1. Get the wedding date. Use the date the user has given. If you don't know it, ask; never guess.
2. Convert it to `YYYY-MM-DD` and run the script. Don't work out the days yourself:

   ```bash
   python3 "${CLAUDE_SKILL_DIR}/scripts/timeline-calc.py" YYYY-MM-DD
   ```

3. Reply with the script's result in one short sentence. If it reports an error, confirm the date with the user and run it again.
