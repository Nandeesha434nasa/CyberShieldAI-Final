# CyberShield AI Architecture

## System overview

CyberShield AI is split into a React frontend and a Python FastAPI backend. The backend contains threat detection, reinforcement-learning, simulation, live-monitoring, and blockchain-ledger components.

```text
React frontend
      |
      | HTTP/JSON
      v
FastAPI application
      |
      +--> XGBoost service -> 15-class prediction
      |
      +--> State encoder -> 26-dimensional PPO observation
      |                         |
      |                         v
      |                    PPO V5 agent
      |                         |
      |                         v
      +--> Defense simulator -> MONITOR / ALERT / RATE_LIMIT / BLOCK / ISOLATE
      |
      +--> Blockchain service -> local JSON SHA-256 ledger
      |
      +--> Live-flow monitor -> Scapy flow extraction
```

## Major components

### Frontend

The React application provides dashboard, threat detection, live monitoring, blockchain, report, settings, and not-found views. API communication is implemented with Axios.

### XGBoost service

`backend/app/services/xgboost_service.py` loads `xgboost_baseline.joblib`. It validates exactly 40 numeric features, predicts one of 15 classes, and returns a confidence value.

### State encoder

`backend/ai/rl/agent/state_encoder.py` creates a 26-dimensional state:

- 15 features for attack-type one-hot encoding
- 1 XGBoost-confidence value
- 1 threat-severity value
- 1 packet-rate value
- 1 byte-rate value
- 1 active-threat count
- 5 features for previous-action one-hot encoding
- 1 available-resource value

### PPO agent

The PPO V5 model reads the encoded state and selects an action from five discrete choices. The integration path loads `cybershield_ppo_v5.zip` and performs deterministic prediction.

### Defense simulation

The network, firewall, and resource simulators evaluate an action and calculate threat reduction, traffic reduction, resource cost, legitimate-traffic impact, and response effectiveness. These components do not modify an operating-system firewall.

### Blockchain-style ledger

`backend/blockchain/` implements local blocks and hash-chain validation:

- Genesis block
- Security event fields
- UTC timestamp
- SHA-256 current hash
- Previous block hash
- Persistent JSON storage

This is a single-node private ledger, not a decentralized blockchain.

## Defense API data flow

1. A client sends 40 feature values and a source IP to `POST /api/defense/analyze`.
2. The XGBoost service returns the predicted class and confidence.
3. The network simulator generates a controlled network context.
4. The state encoder constructs the PPO observation.
5. PPO deterministically predicts one of five actions.
6. The defense executor runs the selected action in simulation mode.
7. The blockchain service appends a security event to the JSON ledger.
8. The API returns prediction, action, defense, network-context, and block information.

## Communication boundaries

- Frontend to backend: HTTP and JSON over FastAPI
- Backend to XGBoost: direct Python model invocation
- Backend to PPO: direct Stable-Baselines3 inference
- Backend to simulator: direct Python method calls
- Backend to ledger: JSON file read/write
- Live monitor to backend: direct Python service state and API routes
