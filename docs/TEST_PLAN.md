# MVP Test Plan

## Scope
This prototype is local-first and does not call Lovable, external APIs, email, social platforms, or payment services.

## Acceptance checks
1. `pip install -r requirements.txt` completes in a supported Python environment.
2. `streamlit run app.py` opens the dashboard.
3. The portfolio table loads from `data/portfolio_seed.csv`.
4. Search filters visible portfolio rows.
5. Empty brand or cue fields produce a warning.
6. A complete cue form displays FACT / ASSUMPTION / RECOMMENDATION / DECISION labels.
7. The UI explicitly states the cue is untested and does not claim subconscious influence.
8. No write action changes source portfolio data; no external network action is present.

## Manual test cases
- Open with all 10 seed projects and verify they are marked `needs_validation`.
- Search for `Loqta` and verify relevant rows remain.
- Submit an empty cue and verify a warning.
- Submit a sample cue and verify the output says it is a hypothesis.
