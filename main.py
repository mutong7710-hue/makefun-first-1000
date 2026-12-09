from pathlib import Path

PLAYBOOK = (
    "Days 1-3: pick one service businesses already pay for - Shopify speed "
    "fixes, menu/booking pages, spreadsheet cleanup. Build 2 demos with AI. "
    "Days 4-10: pitch 20 prospects a day on Upwork and by email with a free "
    "audit screenshot and one flat price ($150). Days 11-25: deliver 5-7 jobs, "
    "collect 50% upfront via Stripe link, over-deliver in 48h, ask for "
    "testimonial + referral. Days 26-30: raise to $250, pitch past leads "
    "citing results. $1,000 = 7 jobs at $150; the script and proof do the selling."
)


def emit():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(PLAYBOOK, encoding="utf-8")


if __name__ == "__main__":
    emit()
