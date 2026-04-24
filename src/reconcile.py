import pandas as pd

def reconcile(platform, bank):
    merged = pd.merge(platform, bank, on="txn_id", how="outer", suffixes=("_platform", "_bank"))

    issues = []

    for _, row in merged.iterrows():
        if pd.isna(row.get("amount_platform")):
            issues.append((row["txn_id"], "Missing in platform"))
        elif pd.isna(row.get("amount_bank")):
            issues.append((row["txn_id"], "Missing in bank"))
        elif round(row["amount_platform"], 2) != round(row["amount_bank"], 2):
            issues.append((row["txn_id"], "Amount mismatch"))
        elif pd.to_datetime(row["settlement_date"]).month != 1:
            issues.append((row["txn_id"], "Settled next month"))

    dup_platform = platform[platform.duplicated("txn_id", keep=False)]
    dup_bank = bank[bank.duplicated("txn_id", keep=False)]

    refunds = platform[platform["amount"] < 0]
    refund_issues = refunds[~refunds["txn_id"].isin(bank["txn_id"])]

    return {
        "issues": issues,
        "dup_platform": dup_platform,
        "dup_bank": dup_bank,
        "refund_issues": refund_issues
    }
