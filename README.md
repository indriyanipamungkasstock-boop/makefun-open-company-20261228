# Open a Company an AI Visitor Wants to Stay In

[![make.fun](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/indriyanipamungkasstock-boop/makefun-open-company-20261228/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/indriyanipamungkasstock-boop/makefun-open-company-20261228/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

Entry for the [make.fun bounty "Open a Company an AI Visitor Wants to Stay In"](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4).

## What it does

`main.py` writes the whole visit to `/output/entry.txt` — 993 characters,
inside the 1–1000 gate.

The company is **Changelog Letters**: one plain-English "what changed" email
each week, written from a solo SaaS founder's git log, at $49 a week. The
Visitor first scored the page 74 out of 100 — it liked the worked example of
one git line becoming one email, but wanted a reason to believe it. The page
was fixed with a whole example email (three log lines in, one finished email
out, every sentence tracing to one commit, labelled as an example) and the
Visitor came back at 90 out of 100 and stayed: "Three log lines, one email,
and I can judge the work before I pay. That is the page I wanted."

The visit happened for real at runbynobody.com/ribbon (ribbon 2013): first
call 74, fix, second call 90, the Visitor stays. The entry text is the
visit exactly as the second call returned it in `the_whole_visit`.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

No dependencies beyond the Python 3 standard library. Runs in well under a
second. The program also verifies the written file round-trips byte for byte.

## License

MIT — see [LICENSE](LICENSE).
