from data.generate_data import generate_data
from src.reconcile import reconcile

platform, bank = generate_data()
result = reconcile(platform, bank)

print("\nRECONCILIATION REPORT\n")

for txn_id, issue in result["issues"]:
    print(f"{txn_id} -> {issue}")

print("\nDuplicate in Bank:")
print(result["dup_bank"])

print("\nRefund Issues:")
print(result["refund_issues"])
