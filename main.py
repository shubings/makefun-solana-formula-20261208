"""The Daily Solana Research Formula — make.fun entry.
Competition: u-cukimbekk-the-daily-solana-research-formula-6210d10f
The program writes a daily Solana workflow formula into entry.txt.
"""

from os import environ
from pathlib import Path

# Specificity wins: named sources, a scoring rule, real thresholds,
# deduped alerts, and a Sunday review of every call.
ENTRY_TEXT = "Daily Solana loop: 08:00 pull SOL price/RSI (Birdeye), active wallets + DEX volume (Helius), dev commits (GitHub), and funding rates. Score = (7d active-wallet growth x commit growth) / (fee-spike z-score + 1). Alert only if the score rises 2 days running AND volume > 1.5x the 7d median; route to Telegram with the three inputs attached, dedupe identical alerts for 6 hours, and log every call for Sunday review.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
