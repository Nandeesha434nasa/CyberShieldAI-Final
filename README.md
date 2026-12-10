# CyberShield AI

CyberShield AI is a prototype for AI-assisted network intrusion detection and simulated autonomous cyber defense. It combines XGBoost threat classification, a Stable-Baselines3 PPO decision agent, and a local SHA-256 hash-linked event ledger.

![Status](https://img.shields.io/badge/status-prototype-orange)
![Python](https://img.shields.io/badge/python-3.10-blue)
![Frontend](https://img.shields.io/badge/frontend-React%20%2B%20TypeScript-61dafb)

## Implemented workflow

```text
Network input / live capture
            |
            v
40-feature threat extraction
            |
            v
XGBoost (15 classes)
            |
            v
26-dimensional PPO state
            |
            v
PPO action: MONITOR | ALERT | RATE_LIMIT | BLOCK | ISOLATE
            |
            v
Defense and resource simulation
            |
            v
SHA-256 JSON event ledger
            |
            v
React dashboard
```

## Features

- XGBoost inference for exactly 40 numerical network features
- 15 supported traffic classes, from Benign through Web Attack - XSS
- PPO V5 agent with a 26-dimensional observation and five defensive actions
- Gymnasium-based network, firewall, and resource simulation
- FastAPI endpoints for threat detection, defense analysis, live monitoring, and blockchain records
- React 19 dashboard with threat, live-monitoring, report, settings, and blockchain views
- Local JSON blockchain-style ledger with SHA-256 block hashes and chain-integrity validation

## Technology stack

| Area | Technologies |
|---|---|
| Backend | Python 3.10, FastAPI, Uvicorn, Pydantic |
| Detection | XGBoost, NumPy, pandas, scikit-learn, Joblib |
| Reinforcement learning | PPO, Stable-Baselines3, Gymnasium, PyTorch |
| Network monitoring | Scapy |
| Blockchain-style logging | Python, SHA-256, JSON |
| Frontend | React 19, TypeScript, Vite, Tailwind CSS, Axios, Recharts |

## Repository structure

```text
backend/
  ai/
    datasets/final/
    integration/
    models/
    preprocessing/
    rl/
  app/
    routes/
    services/
  blockchain/
frontend/
docs/
reports/
scratch/
```

## Setup

### 1. Backend

Use Python 3.10 for the supported runtime.

```bash
cd backend
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Start the API:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

API documentation is available at `http://127.0.0.1:8000/docs`.

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

The Vite development server is normally available at `http://localhost:5173`.

## Key API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/api/xgboost/predict` | Predict one of 15 traffic classes from 40 features |
| `POST` | `/api/defense/analyze` | Run XGBoost, PPO, defense simulation, and ledger recording |
| `GET` | `/api/live-monitor/flows` | Retrieve live-flow monitoring information |
| `GET` | `/api/blockchain/records` | Retrieve ledger blocks |
| `GET` | `/api/blockchain/status` | Retrieve ledger status |

See `backend/app/routes/` for the complete route inventory.

> `POST /api/defense/analyze` is state-changing: a successful request adds an event to the local blockchain ledger. Use an isolated project copy for repeated testing.

## Testing

Start from the `backend` directory.

```bash
python -m pytest tests -q
python -m ai.rl.agent.state_encoder
python -m ai.rl.agent.ppo_agent
```

The repository also contains integration evidence in:

- `docs/testing/END_TO_END_TEST_REPORT.md`
- `reports/Phase_8_Evidence/`
- `reports/CyberShieldAI_Complete_Project_Handover_Report.docx`

## Recorded validation

The project report documents four controlled end-to-end scenarios:

| Scenario | XGBoost result | PPO action |
|---|---|---|
| Benign | `0.9982` confidence | `MONITOR` |
| DDoS | `0.9999` confidence | `BLOCK` |
| PortScan | `0.9999` confidence | `BLOCK` |
| Web Attack - Brute Force | `0.8644` confidence | `BLOCK` |

The isolated test ledger reached 25 blocks, with no reported hash/link errors. The original 21-block ledger remained unchanged during that test.

Additional previously reported XGBoost model metrics are retained in project reports, but they should be reproduced from saved evaluation artifacts before being presented as independently verified benchmark results.

## Important limitations

- Defense actions are simulated. The repository does not demonstrate enforcement through an operating-system firewall.
- The blockchain implementation is a local, single-node JSON hash-linked ledger, not a decentralized blockchain network.
- Live network capture depends on platform permissions and Scapy/Npcap availability.
- Some dashboard and report values may use mock or static data.
- Production state construction differs from parts of the training environment and uses some fixed/simulated values.
- Training logs sufficient to independently verify PPO convergence were not retained.
- The repository does not establish production-ready cyber-defense effectiveness.

## Dataset and model documentation

The project reports identify the training data as CIC-IDS2017/2018-derived network-flow data. The repository currently contains final test arrays and model artifacts, but the complete raw dataset acquisition and exact preprocessing provenance should be documented by the project owner before the repository is described as fully reproducible.

- XGBoost test features: `backend/ai/datasets/final/X_test.npy`
- XGBoost test labels: `backend/ai/datasets/final/y_test.npy`
- Model configuration: `backend/ai/models/model_config.json`
- Selected feature details: `backend/ai/evaluation/Selected_Features.txt`
- Saved XGBoost model: `backend/ai/models/saved/xgboost_baseline.joblib`
- Saved PPO model: `backend/ai/models/saved/rl/cybershield_ppo_v5.zip`

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
