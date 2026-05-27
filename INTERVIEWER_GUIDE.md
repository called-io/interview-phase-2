# Interviewer Guide

This project is designed for a 30-45 minute live interview for a junior Associate Full Stack Product Engineer candidate.

The starter app is intentionally small and already has a working full-stack flow. The candidate should make one focused change, verify it, and explain their thinking.

## Recommended Flow

- 5 minutes: candidate reads the README and starts the app.
- 5-10 minutes: candidate explores the existing filters, API, and React Query hooks.
- 15-20 minutes: candidate implements the task.
- 5-10 minutes: candidate manually verifies behavior and adds or updates one test.
- 5 minutes: discussion.

## Primary Task Wording

Please add a `Needs Contact` filter.

When enabled, it should show members whose `last_contacted_at` is empty or more than 30 days ago.

## Clarifications You Can Give

- The filtering should happen in the backend API.
- `last_contacted_at = null` counts as needing contact.
- The exact boundary for "more than 30 days ago" is not worth over-optimizing. Accept any reasonable implementation the candidate can explain.
- The UI can be a checkbox, toggle, or simple filter control that fits the existing filter area.
- A member list badge, text label, or subtle visual marker is fine for the indicator.
- AI tooling is allowed, but the candidate should explain the generated code they keep.

## Suggested Questions

- Where did you find the existing filter pattern?
- What edge cases did you consider?
- How did you make sure the backend and frontend agree?
- What did AI help with?
- Did you change anything after reviewing the AI output?
- How did you verify the behavior?
- What would you improve if you had another hour?

## Evaluation Rubric

Strong signals:

- Finds and follows existing patterns.
- Keeps the implementation small.
- Handles null `last_contacted_at` values.
- Wires the backend API and frontend query params cleanly.
- Adds or updates a focused test.
- Manually verifies the feature.
- Can explain tradeoffs and AI-assisted decisions.

Acceptable signals:

- Produces a working solution with minor rough edges.
- Basic manual verification.
- Understandable code, even if not polished.
- Needs some prompting but responds well.

Concern signals:

- Large unrelated refactors.
- Hardcoded fragile logic.
- No verification.
- Cannot explain code they added.
- Lets AI output drive the solution without review.
- Gets stuck because they do not inspect the existing code.

## Optional Stretch

Only use this if the candidate finishes the primary task early.

Sort members who need contact to the top of the list. Frontend-only sorting is acceptable unless the candidate makes a good case for backend sorting.

## What Not To Overweight

- Perfect styling.
- Perfect date boundary choices.
- Deep Django knowledge.
- Complex TypeScript types.
- Production-ready deployment.

This interview should primarily evaluate clear thinking, code reading, simple implementation, and communication.

