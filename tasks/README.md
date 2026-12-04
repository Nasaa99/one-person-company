# Tasks folder

The coordinator writes task files here. Agents read their own task
file, do the work, save the deliverable in `output/`, and then mark
the task done in the task file.

Rules:

- One task file per role per round. Round 1 files are named
  `task-writer.md`, `task-designer.md`, `task-marketer.md`, and
  `task-reviewer.md`.
- Revision files add `-revision` at the end, for example
  `task-writer-revision.md`.
- No one copies work between agents by hand. If an agent needs another
  agent's work, it reads that agent's file in `output/`.
- A task is only done when the output file named in the task is saved
  in `output/` and the Done box in the task file is checked.
