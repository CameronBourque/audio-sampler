# Plan steps

The plan has one folder for each phase, one file for each step, and one commit for each task.

## Checked by the script

- `plan-folder` Keep every step inside a phase folder. Only `README.md` sits directly in `docs/plan`.
- `phase-sections` Give each phase `README.md` a "Steps" section and a "Done when" section.
- `step-name` Number step files in order, such as `01-set-up-the-split.md`.
- `step-order` List every step once in the phase `README.md`, in number order.
- `step-sections` Give each step a "Tasks" section and a "Done when" section.
- `step-tasks` Write 1 to 5 tasks in each step, in the form `1. [ ] Task`.

## Checked by a person

- Make each task one commit that leaves the project working.
- If a task needs two commits, make it two tasks. When a step then has more than five tasks, split the step.
- Write "Done when" as something a person can observe or a script can test.
- Check the box in the same commit that finishes the task.
- If the work changes the plan, update the later steps in that commit too.
