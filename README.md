# One-Person Company: BrightReach Marketing

CS4680 Prompt Engineering
Project: Your One-Person Company

## What this is

I am the boss of a small marketing agency called BrightReach Marketing.
I do not do the client work myself. A team of AI agents does it, each
with its own role, its own terminal in Herdr, and its own instruction
file.

The client job is a 30 second promotional video package for a free
online workshop for college students. The full boss request is in
`boss/request.md`. That same request is also used for the single AI
baseline, so the comparison is fair.

## Team

| Role | File | Tool in Herdr | Main job |
| --- | --- | --- | --- |
| Coordinator | `roles/coordinator.md` | Antigravity CLI | Takes my request, writes task files, checks that work is done |
| Writer | `roles/writer.md` | Claude Code | Writes the spoken script and the captions |
| Designer | `roles/designer.md` | Claude Code | Makes the storyboard and the on-screen text plan |
| Marketer | `roles/marketer.md` | Claude Code | Makes the posting plan for TikTok and Instagram |
| Reviewer | `roles/reviewer.md` | Antigravity CLI | Checks all the work, sends it back once, checks it again |

I only talk to the coordinator. I do not talk to the other agents
directly, and I do not copy work between agents by hand. Everything
moves through files in `tasks/` and `output/`.

## How the work flows

1. I give the request in `boss/request.md` to the coordinator only.
2. The coordinator reads it and writes one task file per role in
   `tasks/`, using `tasks/TASK_TEMPLATE.md`.
3. Each agent reads its own task file, does the work, and saves its
   deliverable in `output/` with the file name its task asked for.
4. Each agent marks its task done in its task file when it is finished.
5. The reviewer reads everything in `output/` and writes
   `output/review-v1.md`. At least one piece of work gets sent back
   with a revision task.
6. The agent fixes its work, the reviewer checks it again and writes
   `output/review-v2.md`.
7. The coordinator writes a short summary in `output/final-summary.md`
   and reports back to me.

## Prompt engineering used here

- Role prompting: each agent gets one clear job and is told what it
  does not do.
- Task decomposition: the coordinator splits one big request into
  small task files, one per role.
- File based handoff: agents pass work through files with fixed names,
  not through me copying text between terminals.
- Clear inputs and outputs: every role file lists what it reads, what
  it saves, and the exact file name to use.
- Constraints: word counts, time limits, and honesty rules (no invented
  experience, rewrite AI drafts in your own voice) are written into the
  roles and the tasks.
- Quality bar and checklist: every role file ends with a short checklist
  the agent checks before it marks a task done.
- Review loop: a separate reviewer role checks the work against the
  request, sends at least one thing back, and checks the fix.

## Deliverables and comparison

- Team deliverables: `output/script.md`, `output/storyboard.md`,
  `output/posting-plan.md`, with `output/review-v1.md`,
  `output/review-v2.md`, and `output/final-summary.md`
- Baseline: `baseline/baseline-output.md`, the same request done by a
  single AI in one prompt (`baseline/baseline-prompt.md`)
- Comparison: `comparison/comparison.md`
- Demo video: `demo/OnePersonCompany_Demo_Herdr.mp4`
- Herdr setup steps: `docs/herdr-setup.md`
