# QA Review — Round 2 (`review-v2`)

**Reviewed files:**
- `output/script.md` (unchanged from Round 1)
- `output/storyboard.md` (revised)
- `output/posting-plan.md` (revised)

**Reference:** `boss/request.md`, `roles/reviewer.md`, `output/review-v1.md`, `tasks/task-reviewer-revision.md`

**Overall verdict:** **PASS.** Every Round 1 send-back item in `output/storyboard.md` and `output/posting-plan.md` is **fixed**, there are no regressions, and all three deliverables now agree with each other and with `boss/request.md`. No further send-backs are needed.

---

## 1. Round 1 (`output/review-v1.md`) Item Tracker

### A. Designer (`output/storyboard.md`)

| Round 1 Item | Status | What was checked in the revised `output/storyboard.md` |
|---|---|---|
| **Designer Issue 1:** Scene 3 on-screen text exceeded the storyboard's 2-line / ~6-words-per-line rule (was 3 lines, 13 words) | **Fixed** | Scene 3 on-screen text is now 2 short lines / 5 words (`**Apply Smarter**` / `Free online workshop`), matching `Visual style -> Text size` (line 46) and `Reading-time check` (line 32), while the spoken line and bottom captions carry the full title. |
| **Designer Issue 2:** Scenes 5 and 8 had redundant 2-second headlines repeating the spoken captions verbatim | **Fixed** | Scenes 5 and 8 now use `*(captions only)*` in the `On-screen text` column, explained in `Two kinds of text on screen` (line 8), `Reading-time check` (line 31), and `Visual style -> Colors` (line 43, which updated the teal accent example from Scene 5 to Scene 10). |
| **Designer Issue 3:** Scene 10 end card was missing the `[date/time]` placeholder | **Fixed** | Scene 10's end card now shows `**Save your spot**` / `[date/time]` / `[signup link]`, with a clear voiceover note explaining that the spoken line stays `"Save your spot at [signup link]."` in the script and can be read as `"link in bio"` once a real URL is live. |
| **Designer Note 1:** Spoken `[signup link]` (Scene 10) | **Fixed** | `output/script.md` remains untouched; Scene 10 and Note #1 explicitly document keeping the spoken line as written now and reading `"link in bio"` once a real URL exists, matching `output/posting-plan.md`. |
| **Designer Note 2:** Long workshop title (Scene 3) | **Fixed** | Note #2 updated to reflect the 2-line Scene 3 headline (`Apply Smarter` / `Free online workshop`) while keeping the full title in spoken audio and captions. |
| **Designer Note 3:** `"Free"` said twice | **Fixed** | Note #3 updated to confirm `"free"` is spoken only once (Scene 3) while Scene 9 says `"No cost, just your time."` and shows **Free** on screen. |
| **Designer Note 4:** Captions + headlines together | **Fixed** | Note #4 updated to confirm Scenes 5 and 8 are `*(captions only)*` while all other scenes keep short non-duplicative headlines. |
| **Designer Note 5:** Open questions (speaker & branding) | **Fixed** *(kept open for team)* | Note #5 appropriately keeps the unresolved boss-request questions (on-camera speaker vs. voiceover, brand colors/logo) visible without guessing. |
| **Designer Note 6:** Placeholders (`[date/time]`, `[signup link]`) | **Fixed** | Note #6 updated to confirm both `[date/time]` and `[signup link]` appear on Scene 10's end card, matching `output/posting-plan.md`, with no invented details. |

### B. Marketer (`output/posting-plan.md`)

| Round 1 Item | Status | What was checked in the revised `output/posting-plan.md` |
|---|---|---|
| **Marketer Issue 1:** Stale `"storyboard not saved yet"` notes (lines 5 & 101) and unverified alignment with `output/storyboard.md` | **Fixed** | Line 5 now states `Based on: output/script.md and output/storyboard.md. Checked against both...` and the stale `"Once output/storyboard.md is saved"` open item has been removed. |
| **Marketer Issue 2:** Cross-file alignment details (opening hook `"Blank page?"`, Scene 10 end card `[date/time]` + `[signup link]` + `(link in bio)`, and optional TikTok closing line alignment) | **Fixed** | New `How the captions pair with the video` subsection (lines 43–49) explicitly connects both captions to Scenes 1–2 (`"Blank page?"` / `"You're not alone"`), Scene 9 (`"No cost, just your time."`), and Scene 10 (`[date/time]` + `[signup link]` on the end card + `(link in bio)` / IG Story link sticker). TikTok's closing line (line 21) now reads `No cost, just your time. Save your spot: [signup link] (link in bio)`, matching `output/script.md` and the Instagram caption. |

### C. Writer (`output/script.md`)

| Round 1 Item | Status | What was checked |
|---|---|---|
| **Round 1 note on `[signup link]` spoken line** | **Fixed / Verified unchanged** | `output/script.md` was not modified (82 spoken words; exact match with 17 caption lines), and `output/storyboard.md` Scene 10 + Note #1 now document how the spoken line transitions to `"link in bio"` once a real URL replaces `[signup link]`. |

---

## 2. Full `boss/request.md` Checklist (Round 2 Re-check)

| # | Requirement (`boss/request.md`) | Status | Verification Notes |
|---|---|---|---|
| 1 | 30-second promotional video package | **PASS** | All three files (`output/script.md`, `output/storyboard.md`, `output/posting-plan.md`) are complete and aligned. |
| 2 | Exact workshop name: `"Apply Smarter: Use AI to Help With Job Applications"` | **PASS** | Exact wording appears in `script.md` (spoken + captions), `storyboard.md` (Scene 3 spoken + captions), and `posting-plan.md` (both TikTok and Instagram captions). |
| 3 | Audience: college students applying for internships and jobs | **PASS** | Clearly targeted across all three files. |
| 4 | Free and online stated clearly | **PASS** | Stated in `script.md`, `storyboard.md` (Scenes 3 & 9), and `posting-plan.md` (both captions). |
| 5 | Spoken script (~30 seconds; 75–85 words) | **PASS** | Verified **82 words** in `output/script.md` (no regressions). |
| 6 | Storyboard shows what is on screen for each part of the script (~30s total) | **PASS** | All 10 scenes cover the 82-word spoken script verbatim; scene durations sum to **30 seconds** (`3+2+6+4+2+3+3+2+2+3`). |
| 7 | Captions match the spoken script word for word | **PASS** | All 17 caption lines in `output/script.md` match the spoken script word for word. |
| 8 | On-screen text is short, readable, and uncluttered | **PASS** | Headlines are 1–4 words and ≤2 lines; Scenes 5 and 8 use `*(captions only)*`; Scene 10 end card is 3 short lines held for 3s. |
| 9 | Posting plan for TikTok and Instagram | **PASS** | Full captions for both platforms, 8 relevant hashtags each (≤8), student-focused timing + rationale, 1 pinned comment each, and complete "what not to do" list. |
| 10 | Honesty message (draft & practice; never invent experience; rewrite in own voice) | **PASS** | Preserved across `script.md`, `storyboard.md` (Scenes 4, 6, 7, 8), and `posting-plan.md` (both captions and "what not to do"). |
| 11 | Friendly, plain tone; no hype; no promises about getting a job or internship | **PASS** | No hype and no job/internship promises in any file. |
| 12 | Clear placeholders used instead of made-up dates, times, or links | **PASS** | `[date/time]` and `[signup link]` are used consistently across `storyboard.md` (Scene 10) and `posting-plan.md` (captions, timing, pinned comments), and `[signup link]` in `script.md`. |
| 13 | Cross-file agreement across `script.md`, `storyboard.md`, and `posting-plan.md` | **PASS** | Workshop name, hook, honesty points, closing line (`"No cost, just your time."`), placeholders, and bio-link workflow all agree across the three files. |

---

## 3. Final Decision & Remaining Open Items

- **Final QA decision:** **PASS — Approved.** All Round 1 send-back items are closed and no file requires another revision.
- **Unresolved inputs noted for the Coordinator / Boss (not QA fails):**
  - Confirm real `[date/time]` and `[signup link]` before publishing and replace placeholders in the end card, captions, pinned comments, and bio.
  - Confirm on-camera speaker vs. voiceover option, optional brand colors/logo, and which TikTok/Instagram account(s) will post.
