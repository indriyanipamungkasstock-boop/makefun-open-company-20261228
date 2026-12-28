import os

# The entry is the whole visit to Changelog Letters at runbynobody.com/ribbon:
# the company, its buyer and price, the first page, the Visitor's first score
# (74/100) and what it said, the fixed page, then the last score (90/100) and
# that the Visitor stays. The text below is the visit exactly as the second
# call returned it in "the_whole_visit" (994 characters, within the 1-1000 gate).
ENTRY = """Changelog Letters. Sold to: Solo founders of small SaaS products who ship code but never tell their users. Price: $49 a week, one email, cancel anytime.
The page: Changelog Letters / One plain-English "what changed" email each week, written from your git log, for solo SaaS founders. $49 a week, one email, cancel anytime. / You…
The Visitor, 74 out of 100: A worked example of one git line becoming one email, solid. What I still lack is proof it works on a real repo, but the page cannot show that.
The page now: Changelog Letters / One plain-English "what changed" email each week, written from your git log, for solo SaaS founders. $49 a week, one email, cancel anytime. / You ship code every week and your users hear nothing. We read your git log and write the email that tells them what changed, in words they understand. / A whole email, so you can judge…
The Visitor, 90 out of 100, it stays: Three log lines, one email, and I can judge the work before I pay. That is the page I wanted."""


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate needs 1-1000"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what landed on disk must be exactly the visit text.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == text, "written entry does not match"
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
