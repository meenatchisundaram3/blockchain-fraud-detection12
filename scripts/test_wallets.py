import sys, os
backend_dir = os.path.abspath('backend')
sys.path.insert(0, backend_dir)
os.chdir(backend_dir)
from app.api.v1.wallets import perform_wallet_behavior_audit

presets = [
    ('0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045', 'Vitalik.eth (Whale)'),
    ('0x1a9C8182C09F50C8318d769245beA52c32BE35BC', 'Uniswap V3 Deployer'),
    ('0x9965A42D1C1B3A06B92451C2C90312F6C7D1B904', 'Tornado Cash Mixer Bot'),
    ('0x28C6c06298d514Db089934071355E5743bf21d60', 'Binance Hot Wallet')
]

for addr, label in presets:
    res = perform_wallet_behavior_audit(addr)
    print(f"\n=== {label} ({addr}) ===")
    print(f"  Risk: {res['risk_score']}/100")
    print(f"  Age: {res['wallet_age_days']} Days | Txs: {res['tx_count']} | Suspicious: {res['suspicious_tx_count']}")
    print(f"  Balance: {res['behaviors']['balance_eth']} ETH")
    print(f"  Funding: {res['behaviors']['funding_origin']}")
    print(f"  Cyclic: {res['behaviors']['cyclic_transfers']} | High Freq: {res['behaviors']['high_tx_frequency']}")
