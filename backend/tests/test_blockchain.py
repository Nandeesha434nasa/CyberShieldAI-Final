from blockchain.block import Block
from blockchain.blockchain import Blockchain
from blockchain.event import SecurityEvent


def test_block_hash_and_chain_validation(tmp_path):
    ledger = Blockchain(storage_path=tmp_path / "blockchain.json")

    event = SecurityEvent(
        attack_type="DDoS",
        source_ip="192.0.2.10",
        severity="High",
        xgboost_confidence=0.9999,
        ppo_action="BLOCK",
    )

    ledger.add_security_event(event)

    assert len(ledger.chain) == 2
    assert ledger.chain[-1].previous_hash == ledger.chain[-2].hash
    assert ledger.is_chain_valid()


def test_block_hash_is_sha256_hex():
    block = Block(index=1, event={"event": "test"}, previous_hash="0")

    assert len(block.hash) == 64
    assert block.hash == block.calculate_hash()
