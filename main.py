"""The First $1,000 Playbook.

Writes one short, realistic plan for making $1,000 in the first week
with an AI agent to /output/entry.txt (1-900 UTF-8 characters, as the
bounty requires). The plan is a fixed text: the same input always
produces the same output, so the two grading runs are byte-identical.

The plan: missed-call text-back for local salons and dentists.
The agent does the research (Google Maps), the outreach (100 pitched),
the build (Twilio text-back flow) and the delivery (answering missed
calls by text). Clients pay $250 setup each; 4 clients = $1,000.
Start cost $15; money lands by bank transfer or Stripe, Days 4-7.
"""

import os
from pathlib import Path

PLAN = (
    "Day 1: pick one job \u2014 missed-call text-back for local salons and dentists. "
    "Your AI agent pulls 200 businesses off Google Maps, flags the ones with no "
    "online booking, and drafts a two-line pitch for each. "
    "Day 2: the agent sends 100 personalised WhatsApp and email pitches offering a "
    "free 7-day trial; expect about 5 replies and 2 yeses. "
    "Day 3: for each yes, the agent builds the text-back flow in one evening "
    "(Twilio number plus a short script, $15 credit). "
    "Day 4: go live \u2014 the agent answers every missed call by text and books the "
    "appointment. Each trial converts to a $250 setup fee once the first booking "
    "lands, paid by bank transfer or Stripe. "
    "Day 5-7: the agent follows up the other replies and closes 2 more clients. "
    "4 clients x $250 = $1,000, landing Days 4-7. "
    "Start cost: $15. First step today: list 20 salons near you and let the agent "
    "write the first pitch."
)

MAX_CHARS = 900


def main() -> None:
    text = PLAN.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"plan is {len(text)} chars, must be 1-{MAX_CHARS}")
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    # Read back what was written: the grading harness reads this file, so
    # confirm on disk it is byte-identical to the plan before reporting ok.
    if out_path.read_text(encoding="utf-8") != text:
        raise SystemExit("entry.txt on disk does not match the plan")
    print(f"wrote {out_path} ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
