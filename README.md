# coframe-cro-test-plan

A tiny script (Python stdlib only) that turns a real [Coframe](https://start.coframe.com/) free CRO scan into a ranked before/after test plan with a sample-size estimate.

## What came from Coframe, what is mine

| From Coframe's free scan (real, 2026-11-30) | Added by me |
|---|---|
| Conversion score 19/100 for abhaypadmanabhan.com | Page facts read from the live site |
| Four sub-scores (analytics 0/25, A/B testing 0/25, personalization 0/25, hosting & CDN 19/25) | Metric, before, after, effort, impact, confidence per idea |
| Nine experiment idea titles, and the proposal text for one (hover preview) | Ranking: impact x confidence / effort |
| | Sample-size math and the baseline/lift assumptions |

`audit.json` keeps the two halves in separate keys, and the generated plan labels them.

The full report sits behind a reCAPTCHA checkbox plus an email step. I did not solve it or unlock the report. The nine idea titles were in the scan page's text behind the blur, so that is all I used.

## Run it

```sh
python3 -I -m unittest discover -s tests   # 6 tests
python3 -I cro_plan.py audit.json          # prints TEST-PLAN.md
python3 -I cro_plan.py audit.json --baseline 0.05 --lift 0.3
```

`TEST-PLAN.md` is the checked-in output of the first command.

## Reproduce the scan

1. Open https://start.coframe.com/, enter the site URL, press Scan. About 40 seconds, no login.
2. Screenshots of the result are in `evidence/`.

## Honest limits

- Coframe reported "Traffic unavailable", so baseline conversion (3%) and detectable lift (+50%) are assumptions. At those numbers one test needs about 2,500 visitors per arm, which this site will not get quickly. The plan says so.
- The 1-3 ratings are my judgment, not Coframe's ranking.
