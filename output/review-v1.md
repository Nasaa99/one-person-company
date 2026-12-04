# QA Review — Round 1 (`review-v1`)

**Reviewed files:**
- `output/script.md`
- `output/storyboard.md`
- `output/posting-plan.md`

**Reference:** `boss/request.md`, `roles/reviewer.md`, `tasks/task-reviewer.md`

**Overall status:** **Changes requested.** `output/script.md` passes Round 1. `output/storyboard.md` and `output/posting-plan.md` have specific issues and are sent back for fixes before Round 2 review (`output/review-v2.md`).

---

## 1. Boss Request Checklist (Item by Item)

| # | Requirement (`boss/request.md`) | Status | Notes / File |
|---|---|---|---|
| 1 | 30-second promotional video package | **PASS** | All three package deliverables exist (`script.md`, `storyboard.md`, `posting-plan.md`). |
| 2 | Exact workshop name: `"Apply Smarter: Use AI to Help With Job Applications"` | **PASS** | Exact match across `script.md`, `storyboard.md` (Scene 3), and `posting-plan.md` (both captions). |
| 3 | Audience is college students applying for internships and jobs | **PASS** | Explicitly addressed in `script.md` ("Applying for internships or jobs?", "for college students"), `storyboard.md` (First 3 seconds + Scene 3), and `posting-plan.md`. |
| 4 | Workshop is clearly stated as free and online | **PASS** | Stated in `script.md` ("free online workshop", "No cost, just your time."), `storyboard.md` (Scenes 3 & 9), and `posting-plan.md` (both captions). |
| 5 | Spoken script (~30 seconds to read out loud; 75–85 words) | **PASS** | Verified word count in `output/script.md` is **82 words** (`[signup link]` counted as 2 words), ~30s at ~2.7 words/sec. |
| 6 | Storyboard shows what is on screen for each part of the script (~30s total) | **PASS** | `output/storyboard.md` covers all 82 words across 10 scenes; durations add up to **30 seconds** (`3+2+6+4+2+3+3+2+2+3`). |
| 7 | Captions match the spoken script word for word | **PASS** | All 17 caption lines in `output/script.md` match the 82-word spoken script verbatim. |
| 8 | On-screen text is short, readable, and non-cluttered | **FAIL** | `output/storyboard.md` Scene 3 breaks its own 2-line / ~6-words-per-line rule (3 lines, 13 words), and Scenes 5 & 8 repeat the 2-second bottom captions nearly verbatim. |
| 9 | Posting plan covers TikTok and Instagram (full captions, ≤8 hashtags, timing rationale, pinned comments, what-not-to-do) | **PASS** | Both full captions written; 8 hashtags per platform; student-focused timing + rationale; 1 pinned comment each; full "what not to do" list. |
| 10 | Honesty message included (AI helps draft & practice; do not invent experience; rewrite in own voice) | **PASS** | Present explicitly in `script.md`, `storyboard.md` (Scenes 4, 6, 7, 8), and `posting-plan.md` (both captions and "what not to do"). |
| 11 | Friendly, plain tone; no hype; no promises about getting a job or internship | **PASS** | Tone is plain and grounded across all three files; no job/internship guarantees anywhere. |
| 12 | Clear placeholders used instead of made-up dates, times, or links | **FAIL** | `script.md` (`[signup link]`) and `posting-plan.md` (`[signup link]`, `[date/time]`) use placeholders properly, but `output/storyboard.md` omits `[date/time]` from Scene 10's end card even though the posting plan promotes `[date/time]`. |
| 13 | Cross-file agreement across `script.md`, `storyboard.md`, and `posting-plan.md` | **FAIL** | `output/posting-plan.md` still states `output/storyboard.md` was not saved yet (lines 5 and 101) and was never reconciled with the finished storyboard (hook, end-card vs. link-in-bio CTA, `[date/time]`). |

---

## 2. Detailed File-by-File Findings

### A. `output/script.md` — **PASS** (with 1 practical note)
- **Word count:** Verified **82 words** (within the 75–85 word range).
- **Workshop title, free/online, audience, honesty, tone:** All accurate and aligned with `boss/request.md`.
- **Captions:** All 17 numbered caption lines match the spoken script word for word.
- **Note on `[signup link]` in spoken script (Designer Note #1):** `Save your spot at [signup link].` keeps the required placeholder cleanly for Round 1. Once a real URL exists, a spoken URL is awkward on TikTok/Reels; at recording time (or if revised later), the speaker can say `"Save your spot at the link in our bio"` while `[signup link]` stays on the end card and in the post caption/bio. Keeping as **PASS** for Round 1 since the task explicitly required the `[signup link]` placeholder in `script.md`.

### B. `output/storyboard.md` — **FAIL** (Send back to Designer)

1. **Issue 1 — Scene 3 on-screen text violates the storyboard's own text-size rule**
   - **Where:** `output/storyboard.md`, Scene table Row 3 vs. `Visual style -> Text size` (line 45).
   - **What is wrong:** Line 45 specifies *"no more than 2 lines and about 6 words per line."* Scene 3's on-screen text uses **3 lines and 13 words** (`Apply Smarter` / `Use AI to Help With Job Applications` / `Free · Online · For college students`), with line 2 at 7 words, while bottom captions are also displaying the full title at the same time.
   - **Concrete fix:** Trim Scene 3's upper on-screen text to 2 short lines (for example: `**Apply Smarter**` / `Free online workshop`), letting the spoken audio and bottom captions carry the full subtitle—or display the full title on 2 clean lines without the 3rd sub-line.

2. **Issue 2 — Redundant headlines on 2-second scenes (Scenes 5 and 8)**
   - **Where:** `output/storyboard.md`, Scene table Rows 5 and 8 (see also `Two kinds of text on screen`, line 8, and `Notes for the Reviewer` #4).
   - **What is wrong:** Line 8 states that on-screen text *"supports the spoken words. It does not repeat them all."* However, in Scene 5 (2s) the headline `The honest part` repeats the spoken caption (`Here is the honest part.`), and in Scene 8 (2s) `Sound like you` repeats the spoken caption (`Your application should sound like you.`). Having both headline and caption say the exact same words in a 2-second cut adds screen clutter without adding meaning.
   - **Concrete fix:** Remove the redundant upper headlines in Scenes 5 and 8 (leave the `On-screen text` cell as *(captions only)* for those 2-second reaction shots), as Designer Note #4 already suggests.

3. **Issue 3 — Scene 10 end card is missing the `[date/time]` placeholder**
   - **Where:** `output/storyboard.md`, Scene table Row 10 and `Notes for the Reviewer` #6.
   - **What is wrong:** `output/posting-plan.md` includes `[date/time]` in both captions and the Instagram pinned comment, whereas Scene 10's end card only includes `Save your spot` and `[signup link]`. Viewers who watch the video without expanding the caption will not see when the workshop takes place, and the editor has no placeholder slot on the end card for the confirmed date/time.
   - **Concrete fix:** Add `[date/time]` to Scene 10's on-screen end card (for example: `**Save your spot**<br>[date/time]<br>[signup link]` or `**Save your spot** — [date/time]<br>[signup link]`) and update Note #6 accordingly.

- **Responses to Designer's "Notes for the Reviewer" (items 1–6):**
  1. *Spoken `[signup link]` (Scene 10):* Good catch—keep the Writer's spoken line untouched for Round 1, and note in the Scene 10 row that once a real link exists, `"link in bio"` can be used in voiceover while the end card displays the link.
  2. *Long workshop title (Scene 3):* Fixed via Issue 1 above (trim to 2 lines so it matches the Visual Style spec).
  3. *`"Free"` said twice (Scenes 3 and 9):* Actually, `"Free"` is only spoken **once** (Scene 3); Scene 9 says `"No cost, just your time."` and only puts `Free` on screen. That is fine and does not need changing.
  4. *Captions + headlines together:* Fixed via Issue 2 above (drop headlines on Scenes 5 and 8).
  5. *Open questions (speaker & branding):* Neutral colors and flexible on-camera/voiceover setup are well handled; keep open questions visible.
  6. *Placeholders:* Fixed via Issue 3 above (add `[date/time]` to the Scene 10 end card).

### C. `output/posting-plan.md` — **FAIL** (Send back to Marketer)

1. **Issue 1 — Stale "storyboard not saved yet" notes and unverified storyboard alignment**
   - **Where:** `output/posting-plan.md`, line 5 and line 101 (also reflected in `tasks/task-marketer.md`, where `Read first` and `Done when` boxes were left unchecked).
   - **What is wrong:** Line 5 states `output/storyboard.md was not saved yet when this plan was written`, and line 101 leaves an open to-do: `Once output/storyboard.md is saved, check that the captions match any on-screen text and the opening hook.` Because `output/storyboard.md` is now saved, the posting plan contains outdated caveats and was never verified against the finished storyboard.
   - **Concrete fix:** Read `output/storyboard.md` (and check off `Read first` / `Done when` in the Marketer's revision task), remove the stale `"not saved yet"` note on line 5 and the `"Once output/storyboard.md is saved"` bullet on line 101, and replace line 5 with a verified alignment statement confirming the plan matches `output/script.md` and `output/storyboard.md`.

2. **Issue 2 — Cross-file alignment details with `output/storyboard.md` need reconciling**
   - **Where:** `output/posting-plan.md`, TikTok caption (lines 15 & 21) and Instagram caption (line 39).
   - **What is wrong:**
     - **Opening hook alignment:** `storyboard.md` opens visually on `"Blank page?"` / `"You're not alone"` with the spoken line `"Lots of students feel that way."` The Instagram caption matches this (`Lots of students feel that way.`), whereas the TikTok caption swaps it for `Same. 🙋`—fine in tone, but the Marketer has not confirmed or noted how the TikTok caption pairs with the storyboard's opening hook (`Blank page?`).
     - **CTA / end-card alignment:** `storyboard.md` Scene 10 shows `[signup link]` on the end card (and will add `[date/time]`), while the captions write `[signup link] (link in bio)` right before line 41 notes that links in captions aren't clickable. The plan should explicitly note that the video end card displays `[date/time]` and `[signup link]` while the post caption reinforces `link in bio` (and IG Story link sticker).
   - **Concrete fix:** Confirm and state in `output/posting-plan.md` how the TikTok/Instagram captions pair with the storyboard's `"Blank page?"` opening hook and Scene 10 end card (`[date/time]` + `[signup link]`, backed up by the bio link). Also verify in TikTok/Instagram captions whether keeping `"No cost, just your time."` (matching `script.md` and the IG caption) in the TikTok caption is cleaner than `"Free, online, just your time."` (since `"free online workshop"` is already in paragraph 2).

*(Note: All other parts of `output/posting-plan.md`—8 hashtags per platform, student-focused evening/lunchtime posting rationale, pinned comment questions, placeholder usage, and the "what not to do" list—are solid and pass.)*

---

## 3. Send-Back List

1. **Designer (`output/storyboard.md`)** — Send back to fix:
   - **Scene 3 on-screen text:** Reduce from 3 lines (13 words) to 2 short lines so it follows the storyboard's `Visual style -> Text size` rule (≤2 lines, ~6 words per line).
   - **Scenes 5 and 8 on-screen text:** Drop the redundant upper headlines (`The honest part` and `Sound like you`) that repeat the 2-second bottom captions verbatim; mark those scenes as captions only.
   - **Scene 10 end card & Note #6:** Add `[date/time]` alongside `[signup link]` on the end card so the video matches the posting plan's placeholders.

2. **Marketer (`output/posting-plan.md`)** — Send back to fix:
   - **Remove stale storyboard caveats:** Read the finished `output/storyboard.md`, remove the `"was not saved yet"` caveat on line 5 and the `"Once output/storyboard.md is saved"` item on line 101, and confirm alignment with `output/storyboard.md` in their place.
   - **Reconcile hook & end-card CTA notes:** Explicitly align the posting plan with the storyboard's `"Blank page?"` opening hook and Scene 10 end card (`[date/time]` + `[signup link]` + bio link), and optionally align the TikTok closing line (`No cost, just your time.`) with `output/script.md` and the Instagram caption.

3. **Writer (`output/script.md`)** — **No send-back needed** (passes Round 1).
