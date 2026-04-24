from data.generate_data import generate_data
from src.reconcile import reconcile

def test_runs():
    platform, bank = generate_data()
    result = reconcile(platform, bank)
    assert isinstance(result, dict)
