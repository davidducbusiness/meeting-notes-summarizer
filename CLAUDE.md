# AI Meeting Notes Summarizer — Portfolio Project

## Project Overview
A web tool that takes a raw meeting transcript and returns a clean, structured summary: decisions made, action items, owners, and deadlines — powered by Claude API.

**Goal:** Demonstrate AI integration skills to Upwork clients. Universal pain point, instant ROI story.

---

## Status
🔴 Not started

---

## Tech Stack
- **Backend:** Python + Claude API (claude-haiku for speed/cost)
- **Frontend:** Simple single-page HTML/CSS/JS (or Astro)
- **Hosting:** Vercel or Railway
- **Input:** Paste transcript into text area
- **Output:** Structured summary rendered on page

---

## Build Plan

### Phase 1 — Core Logic (Python script)
- [ ] Set up Python project with `anthropic` SDK
- [ ] Write prompt that extracts: summary, decisions, action items (owner + deadline), key topics
- [ ] Test with 3–4 sample transcripts
- [ ] Return structured JSON output

### Phase 2 — Web UI
- [ ] Simple single-page HTML form: textarea for input, structured output section
- [ ] Call Python backend via API endpoint (FastAPI or Flask)
- [ ] Style to match portfolio aesthetic (dark, clean)

### Phase 3 — Deploy & Showcase
- [ ] Deploy to Vercel or Railway
- [ ] Create 2–3 sample transcripts for live demo
- [ ] Take screenshots / screen recording for portfolio card
- [ ] Add to davidduchesne.dev/projects with live demo link

---

## Prompt Strategy
Input: raw transcript text
Output format (structured JSON):
```
{
  "summary": "2-3 sentence overview",
  "decisions": ["list of decisions made"],
  "action_items": [
    { "task": "...", "owner": "...", "deadline": "..." }
  ],
  "key_topics": ["topic1", "topic2"]
}
```

---

## Portfolio Card Copy (draft)
**Title:** AI Meeting Notes Summarizer
**Description:** Paste any meeting transcript → get a clean summary of decisions, action items, owners, and deadlines in seconds. Built with Claude API + Python.
**Tags:** Claude API · Python · FastAPI · Workflow Automation
**CTA:** Live Demo →

---

## MEMORY SYSTEM

This folder contains a file called MEMORY.md. It is your external memory for this workspace — use it to bridge the gap between sessions.

**At the start of every session:** Read MEMORY.md before responding. Use what you find to inform your work — don't announce it, just be informed by it.

**Always ask before writing to memory.** Never write to MEMORY.md without asking first — whether David explicitly triggered it or you're proactively suggesting it.

**Proactive memory suggestions.** If something important comes up during a session — a decision, a preference, a key detail — flag it and ask: "Should I add this to memory?" Wait for a yes before writing anything.

**All memories are persistent.** Entries stay in MEMORY.md until David explicitly asks to remove or change them. Do not auto-delete or expire entries.

**Flag contradictions.** If something conflicts with an existing memory, don't silently overwrite it. Flag the conflict and ask how to reconcile it.
