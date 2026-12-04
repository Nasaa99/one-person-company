# Herdr setup

This is the setup that was actually used for the team run in this
project. Herdr ran in a Linux workspace with all five agent panes in
this project folder.

## 1. Install the tools

Install Herdr (from herdr.dev):

- Mac or Linux, in a terminal:
  `curl -fsSL https://herdr.dev/install.sh | sh`
- Or with Homebrew: `brew install herdr`
- Windows, in PowerShell:
  `powershell -ExecutionPolicy Bypass -c "irm https://herdr.dev/install.ps1 | iex"`

Check it worked: `herdr --version` (this run used Herdr 0.9.5)

Herdr does not install the AI tools for you. Install both of these
and log in to each one once, in a normal terminal, before the run:

- Antigravity CLI: command is `agy`
  Install: `curl -fsSL https://antigravity.google/cli/install.sh | bash`
  Log in with a personal Google account (free individual plan).
- Claude Code: command is `claude`
  Log in with a Claude account.

The assignment asks for at least two different AI tools. This team
uses Antigravity CLI for the coordinator and the reviewer, and
Claude Code for the writer, the designer, and the marketer.

Tools that were tried first and did not work for this run:

- Codex: needs a paid ChatGPT plan to log in, which I do not have.
- Gemini CLI: Google ended free individual access on June 18, 2026
  and points users to Antigravity CLI instead. My school account
  could not be used either, the school has Google Cloud Platform
  turned off.
- Pi: it can log in with a Claude plan, but Anthropic charges
  third-party tools against paid extra usage, so it was not free.
- OpenCode: its free built-in models never answered from this
  network.

## 2. Open the workspace

1. Open this project folder in a terminal.
2. Run `herdr` and name the workspace (this run: "A5").
3. Open five panes, one per agent. All five panes must be in the
   same project folder. Check with `pwd` in each pane if I am not
   sure.
4. Rename the panes to the role names so the workspace is easy to
   follow: Coordinator, Writer, Designer, Marketer, Reviewer.

## 3. Start the agents

| Pane | Run | Role |
| --- | --- | --- |
| 1 | `agy` | Coordinator |
| 2 | `claude` | Writer |
| 3 | `claude` | Designer |
| 4 | `claude` | Marketer |
| 5 | `agy` | Reviewer |

In Antigravity CLI, trust the project folder when it asks, and pick
a color scheme on the first run. Antigravity asks before running
shell commands and before creating files. During this run I approved
those prompts in the coordinator and reviewer panes as they came
up. Claude Code ran in auto mode and did not stop for approvals.

## 4. Give each agent its role

Paste the matching start prompt from `prompts/` into each pane:

- Pane 1: `prompts/start-coordinator.md`
- Pane 2: `prompts/start-writer.md`
- Pane 3: `prompts/start-designer.md`
- Pane 4: `prompts/start-marketer.md`
- Pane 5: `prompts/start-reviewer.md`

Each start prompt tells the agent to read its role file and to wait
for its task file. The agents should be standing by, not working yet.

## 5. Start the job

I only talk to the coordinator. I paste the text in
`prompts/boss-message.md` into pane 1 only. Then the coordinator
writes the task files and the team starts.

While it runs, I watch the `tasks/` and `output/` folders fill up.
If an agent sits idle, I check its pane. Most of the time it is
waiting for a task file or for another agent's output file, and the
fix is to tell the coordinator, not the agent. In this run the
marketer and the reviewer each needed one extra message: the
marketer to start once the script was saved, and the reviewer to
write its review file after it had finished checking.

## 6. The review loop

1. When script, storyboard, and posting plan are in `output/`, the
   coordinator writes `tasks/task-reviewer.md`.
2. The reviewer writes `output/review-v1.md` and sends at least one
   thing back.
3. The coordinator writes a revision task for each agent that was
   sent back.
4. The agents fix their files. The reviewer writes
   `output/review-v2.md`.
5. The coordinator writes `output/final-summary.md`.

The job is not finished until `review-v2.md` and `final-summary.md`
exist.

## Common problems

- One agent does all the work itself: its role was not clear, or it
  never read its role file. Stop it, re-paste its start prompt, and
  tell the coordinator to check which panes are open.
- Agents wait forever: a task file is missing, or an agent is waiting
  on an output file that was saved with the wrong name. Check the
  file names against the task files.
- An agent makes up a date or a link: that breaks the rules in the
  role files. Send it back through the reviewer, do not fix it by
  hand.
- An agent finishes its turn without saving its file: tell it in its
  pane to write the file now. This happened with the reviewer in
  this run.
