---
name: wedding-timeline
description: Wedding countdown and planning checklist. Use when the user asks how long until the wedding, for a wedding timeline, what wedding tasks are overdue or due soon, what they should be doing now, or to mark a wedding task done or add one.
---

# Wedding Timeline

Shows how many days are left until the wedding and which planning tasks are overdue or due soon. Each task's due date is counted back from the wedding date.

## Get the wedding date

Use the date the user has given. If you don't know it, ask; never guess. Convert it to `YYYY-MM-DD`.

## Countdown only

For "how long until the wedding?" and similar:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/timeline-calc.py" YYYY-MM-DD
```

Reply with the result in one short sentence.

## What to do now

For a timeline, "what should we be doing now?", or overdue and upcoming tasks:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/timeline-calc.py" YYYY-MM-DD --tasks
```

Tasks due in the next 30 days count as due soon. If the user asks about a different window, such as "this week", add `--soon 7`.

Reply with the countdown, then the overdue tasks, then the tasks due soon, each with its due date. Keep the script's order and dates; don't work out dates yourself. If nothing is overdue or due soon, say so and name the next task coming up.

## Update the checklist

The checklist is `${CLAUDE_SKILL_DIR}/tasks.csv`, with columns `task`, `days_before` and `done`:

- `days_before` is how many days before the wedding the task is due. A negative number means after the wedding, for example `-60` for thank-you notes.
- To mark a task finished, set `done` to `yes`. To add or change a task, edit its row.

Change only what the user asks for, then run the `--tasks` command again to show the updated list.

If the script reports an error, show it to the user and fix the date or the checklist row it names.
