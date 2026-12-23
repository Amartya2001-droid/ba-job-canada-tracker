# BA Job Canada Tracker

This repository tracks a 7-day sprint to become job-ready for a fresher Business Analyst role in Canada.

**Live showcase:** [Open the Healthcare BA dashboard](https://amartya2001-droid.github.io/ba-job-canada-tracker/frontend/index.html)

Explore both SQL report datasets, filter their rows, and review project previews and application tracker data. The dashboard adapts to mobile screens; wide data tables scroll within their panels.

Pages publishes an allowlisted healthcare showcase after tests pass (aggregate CSV reports and SVG previews only). The old frontend bookmark redirects to the public showcase. Personal application/networking trackers, snapshots, frontend scripts and other workspace files are excluded from the deployment artifact. The post-deployment check verifies only the new public assets. Each deployment attempt uses its own artifact name. See [deployment runs](https://github.com/Amartya2001-droid/ba-job-canada-tracker/actions/workflows/deploy-pages.yml) for verified status. Final Power BI PNG/PDF exports remain pending; the SVG previews and SQLite reports are available.

Program reports: [10-day agent program — daily log](https://github.com/Amartya2001-droid/ba-job-canada-tracker/issues/1). Repository rules: [AGENTS.md](AGENTS.md).

## Goal

Local checks require Python 3, Node.js, Bash, and (for SQL report tests) zsh and SQLite. Run `python3 -m unittest discover -s tests -v` for regression tests. Pages runs tests and tracker validation before building the separate allowlisted public artifact. Private trackers remain local to the repository workspace and are not served by that artifact. Local verification leaves the tracked snapshot unchanged.

Build proof of work for a Canadian healthcare focus, turn public data into portfolio-ready analysis, and track targeted applications.

## Current Portfolio Snapshot

- Built 2 healthcare-focused analysis projects with Canadian public data.
- Generated 2 SQLite-backed CSV outputs ready for Power BI.
- Added a local frontend dashboard to preview project progress and explore report outputs.
- Drafted recruiter-facing assets including resume bullets, interview stories, cover-note variants, and dashboard build notes.
- Logged the first five real healthcare application targets (verified live 2026-08-16) with links, posted dates, stack-match scores, and an apply-order rationale in `docs/application-shortlist-rationale.md`.
- Maintained a commit trail so the repo shows consistent project progress.

## Sprint Focus

- Target role: Business Analyst
- Target market: Canada
- Timeline: 7 days
- Current industry focus: Healthcare
- Primary stack: SQL + Power BI
- Selected datasets:
  - Statistics Canada Table 13-10-0701-01 for healthcare wait times
  - Statistics Canada ODHF + Table 17-10-0157-01 for facility access analysis

## Dashboard Preview

Run the local dashboard from the repository root:

```bash
./scripts/serve_frontend.sh 4174
```

Then open:

```text
http://127.0.0.1:4174/frontend/index.html
```

The frontend includes project summaries, direct links to portfolio assets, a live CSV explorer that reads files from `reports/sqlite/`, a machine-readable portfolio snapshot section, a live finish gate for final export assets, a finish coach that recommends the next best move, a live application board plus summary fed by `tracker/applications.csv`, an export locker for final PNG/PDF proof files, a command center for validation commands, and an entry helper that generates copy-ready application tracker rows while saving draft progress locally in the browser.

## Production Path

The local frontend is for local tracking and analytics. GitHub Pages publishes only the separate healthcare showcase; it does not deploy the full frontend.

- Launch checklist: `docs/production-launch-checklist.md`
- Deployment guide: `docs/github-pages-deployment.md`
- Submission runbook: `docs/final-submission-runbook.md`
- Finish status script: `scripts/print_finish_status.sh`
- Verification script: `scripts/verify_portfolio_ready.sh`
- Frontend link validator: `scripts/check_frontend_links.sh`
- Application readiness script: `scripts/check_application_readiness.sh`
- Tracker consistency script: `scripts/check_tracker_consistency.sh`
- Application entry helper: `scripts/add_application_entry.sh`
- Follow-up reminders: `scripts/print_followup_reminders.sh`
- Networking tracker validator: `scripts/check_networking_tracker.sh`
- Application shortlist rationale: `docs/application-shortlist-rationale.md`
- Networking outreach workflow: `docs/networking-outreach-workflow.md`
- Portfolio snapshot export: `scripts/export_portfolio_snapshot.sh`
- Verification workflow: `.github/workflows/verify-portfolio.yml`
- Workflow: `.github/workflows/deploy-pages.yml`

## Visual Proof Assets

Repo-native dashboard previews are available while the final Power BI PNG/PDF exports are pending:

- `assets/screenshots/wait-times-dashboard-preview.svg`
- `assets/screenshots/access-coverage-dashboard-preview.svg`

## Finish Gate

Use `docs/project-finish-checklist.md` to see what is still left before the project is fully finished. The frontend now mirrors this with a live finish coach, export locker, and generated portfolio snapshot so the remaining blockers are visible from the homepage.

## Repo Structure

- `data/` - raw and processed data intake notes
- `docs/` - planning notes, learning notes, and strategy documents
- `frontend/` - local portfolio dashboard for browsing project progress and CSV outputs
- `projects/` - project briefs, dataset notes, and deliverables
- `reports/` - generated CSV outputs for analysis and dashboarding
- `sql/` - starter SQL scripts for staging, cleaning, and KPI generation
- `tracker/` - daily progress, applications, and networking logs
- `templates/` - reusable templates for LinkedIn posts and project writeups

## Immediate Priorities

Use `docs/final-5-day-finish-plan.md` for the current closing-stretch sequence.

1. Convert the SQLite outputs into two Power BI pages.
2. Add screenshots or exports back into the repo once the Power BI pages are built.
3. Build the final Power BI screenshots and save them in `assets/screenshots/`.
4. Keep the frontend dashboard updated as the portfolio homepage.
5. Verify the existing GitHub Pages deployment and refresh it after changes pass QA.
6. Apply only to jobs with 70%+ stack overlap once the project artifacts are polished.

## How We Will Use This Repo

- Update `tracker/daily-progress.md` every day.
- Update `tracker/applications.csv` for each application.
- Update `tracker/networking.csv` for each outreach.
- Create one folder per project inside `projects/`.
- Use `docs/healthcare-positioning.md` to keep resume, LinkedIn, and portfolio messaging aligned.
- Use `docs/sql-powerbi-workflow.md` as the default build process for both projects.
- Use `docs/sqlite-runbook.md` for the full numbered pipeline: download, extract, filter population, build, and run reports.
- Use `scripts/build_healthcare_sqlite.sh` to create a local SQLite database after the raw files are extracted.
- Use `scripts/check_healthcare_outputs.sh` after report generation to confirm the expected wait-time and province coverage outputs are present.
- Use `docs/application-proof-checklist.md` before sending applications so every role includes the right proof links.
- Use `docs/application-tracker-workflow.md` when you start filling real application rows.
- Use `docs/send-ready-application-package.md` when you are actually about to submit a role.
- Use `docs/production-launch-checklist.md` before publishing the dashboard publicly.
- Use `docs/github-pages-deployment.md` for how the live Pages deployment is set up.
- Use `scripts/print_finish_status.sh` when you want one quick snapshot of what is still missing.
- Use `scripts/verify_portfolio_ready.sh` before pushing final launch changes.
- Use `scripts/check_frontend_links.sh` if you want to isolate path or asset-link issues in the frontend.
- Use `scripts/check_application_readiness.sh` before sending the first real application batch.
- Use `scripts/check_tracker_consistency.sh` before trusting the quality of the tracked application rows.
- Use `scripts/export_portfolio_snapshot.sh` to regenerate the machine-readable homepage snapshot.
- Use `scripts/add_application_entry.sh --help` when you want to generate a real tracker row without hand-formatting it.

## Next Step

Build the Power BI dashboard pages from `docs/powerbi-implementation-guide.md`, export the final PNG/PDF assets, and verify the existing GitHub Pages dashboard reflects the merged changes.
