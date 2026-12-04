# Comparison: agent team vs single prompt

Same request both times: the client job in `boss/request.md`.

- Team version: the files in `output/`, made by the agent team
  running in Herdr (coordinator and reviewer in Antigravity CLI,
  writer, designer, and marketer in Claude Code), with the review
  loop. Script, storyboard, and posting plan were checked in
  `output/review-v1.md`, two of them were sent back, fixed, and
  checked again in `output/review-v2.md`.
- Baseline version: `baseline/baseline-output.md`, made by a single
  AI in one prompt, with no roles and no review.

## Side by side

| Check | Team | Baseline (single prompt) |
| --- | --- | --- |
| Script word count | 82 words, counted by the writer and verified again by the reviewer with a counting script | 77 words, counted by hand in the file |
| Script checked by someone other than the writer | Yes, the reviewer verified it in both review rounds | No |
| Captions match the script word for word | Yes, verified in both reviews: all 17 caption lines match the 82-word script | Mostly, they were written in the same pass and not checked by anyone else |
| Storyboard covers the whole script | Yes, 10 scenes, times add up to exactly 30 seconds (3+2+6+4+2+3+3+2+2+3) | Yes on the surface, 5 scenes, but times are rough guesses |
| Storyboard detail | Visual style section, a reading-time check, and a note on the first 3 seconds | Thin: short filming notes, no real style section, pace never checked |
| Posting plan stands on its own per platform | Yes, both captions written in full, each using the full workshop name | Partly: the Instagram caption refers back to the TikTok post |
| Made up facts (dates, links) | None, placeholders used in all files and checked in both reviews | None, placeholders were used |
| Honesty point (no inventing experience) | Present in the script, the storyboard, and both captions, and checked in both reviews | Present in the script and the TikTok caption |
| Work sent back and improved | Yes, 2 files sent back in review v1 with 5 specific fixes, all verified fixed in review v2 | No second pass at all |
| Record of what was checked | `output/review-v1.md`, `output/review-v2.md`, and `output/final-summary.md` | Only the limits list at the end of the baseline file |

## What the team did better

- The review caught problems that were not visible from any single
  file. The storyboard broke its own on-screen text rule in scene 3
  (3 lines and 13 words where its style section says 2 lines, about
  6 words per line), and two short scenes repeated their captions as
  headlines word for word. Only someone checking the storyboard
  against its own rules would catch that.
- Cross-file mistakes got fixed. The marketer wrote the posting plan
  before the storyboard existed, so the plan still said the
  storyboard "was not saved yet" and never checked itself against
  the finished storyboard. The reviewer flagged it, and the revised
  plan now states how its captions pair with the storyboard's
  opening hook and end card.
- The end card almost missed the date. The posting plan promoted
  `[date/time]` in both captions, but the storyboard's end card only
  had `[signup link]`. The reviewer caught the mismatch and the
  designer added `[date/time]` to the end card.
- Every number was actually verified. The reviewer ran counting
  checks on the script word count, the caption match, and the scene
  times instead of trusting what the other agents wrote.

## What the team did worse, or what cost more

- Time and effort. The baseline was one prompt and a few minutes.
  The team version took a coordinator, four more agents, seven task
  files, and two review rounds to reach the final files.
- The team's first drafts were not clean either. The script passed
  review right away this time, but the storyboard and the posting
  plan both had to be sent back. The team only ended up ahead
  because of the review loop, not because the first drafts were
  strong.
- Working in parallel caused one of the problems. The marketer
  started before the storyboard was saved, which is exactly how the
  stale notes got into the posting plan. A single AI writing in one
  pass cannot disagree with itself that way.

## Overall

I would post the team version. Its storyboard follows its own
rules, its end card matches what the captions promise, and every
claim in it was checked by an agent that did not write it. The
baseline is fine for a quick first draft, and it was much faster,
but nothing in it was ever verified, and its storyboard times are
guesses.
