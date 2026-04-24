import pandas as pd
import numpy as np

def generate_data():
    np.random.seed(42)
    n = 20
    dates = pd.date_range("2024-01-01", "2024-01-31")

    platform = pd.DataFrame({
        "txn_id": [f"T{i}" for i in range(n)],
        "date": np.random.choice(dates, n),
        "amount": np.round(np.random.uniform(10, 500, n), 2)
    })

    platform.loc[1, "amount"] = 100.005

    refund = pd.DataFrame([{
        "txn_id": "R1",
        "date": "2024-01-15",
        "amount": -150.00
    }])

    platform = pd.concat([platform, refund], ignore_index=True)

    bank = platform.copy()
    bank["settlement_date"] = pd.to_datetime(bank["date"]) +         pd.to_timedelta(np.random.randint(0, 3, len(bank)), unit="D")

    bank.loc[0, "settlement_date"] = pd.to_datetime("2024-02-01")
    bank = pd.concat([bank, bank.iloc[[2]]], ignore_index=True)
    bank = bank[bank["txn_id"] != "T5"]
    bank["amount"] = bank["amount"].round(2)

    return platform, bank
