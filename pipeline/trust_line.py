"""Opening line for every episode description and Short caption (owner decision Dec 7, 2026).
Viewers who see the platform's AI label should learn in the first line that only the voice is AI
and that the facts are sourced. Keep it accurate: our numbers come from public records AND news reports."""
TRUST_LONG = "AI narrator voice. Real reporting: every number is checked against the public records and news reports listed below."
TRUST_SHORT = "AI narrator voice. Every number is sourced below."
ROLLOUT = "2026-12-07"   # posts dated on/after this must open with the line (headline_check enforces it for Shorts)


def strip(text):
    t = text.lstrip()
    for s in (TRUST_LONG, TRUST_SHORT):
        if t.startswith(s): return t[len(s):].lstrip()
    return t
