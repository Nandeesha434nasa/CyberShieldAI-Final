import numpy as np

from ai.rl.agent.state_encoder import CyberDefenseStateEncoder


def test_state_encoder_shape_and_encodings():
    encoder = CyberDefenseStateEncoder()
    state = encoder.encode(
        attack_type=2,
        xgboost_confidence=0.97,
        threat_severity=0.85,
        packet_rate=5000,
        byte_rate=5000000,
        active_threats=5,
        previous_action=2,
        available_resources=75,
    )

    assert state.shape == (26,)
    assert state.dtype == np.float32
    assert state[:15].sum() == 1.0
    assert state[20:25].sum() == 1.0
    assert float(state.min()) >= 0.0
    assert float(state.max()) <= 1.0
