from pathlib import Path

SCREENING_STEPS = (
    "DAILY SOLANA RESEARCH FORMULA. "
    "1) SCAN: pull the top 20 gainers and new pairs from DexScreener and Birdeye, "
    "filter for liquidity over $50k. "
    "2) VERIFY: check the contract on Solscan, holder count, top-10 concentration "
    "under 30%, and whether liquidity is burned or locked."
)

EVALUATION_AND_EXECUTION = (
    "3) READ: skim the project's X and Telegram for a real team, a shipped product "
    "and a reason to exist beyond the chart. "
    "4) DECIDE: only enter if all three pass, size 1% of the portfolio, stop at -20%, "
    "take profit at +100%. "
    "Rerun every morning with the same checklist; skip anything that fails step 2, "
    "no exceptions."
)

ENTRY_TEXT = " ".join((SCREENING_STEPS, EVALUATION_AND_EXECUTION))

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
