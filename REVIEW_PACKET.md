# REVIEW_PACKET – SHAKTI Energy Intelligence Pipeline

## Entry Point
- main.py → Executes full deterministic pipeline

## Core Modules
- src/pipeline.py → Orchestrates full flow
- src/validation.py → Validates data (ALLOW / FLAG / REJECT)
- src/signals.py → Generates grid intelligence signals

## Data Flow
CSV → Ingestion → Validation → Metrics → Signals → Routing → JSON Output

## Configuration
- config/config.json → All thresholds externalized (no hardcoding)

## Signals Generated
- grid_state → DEFICIT / SURPLUS / BALANCED
- efficiency_band → LOW / MEDIUM / HIGH
- renewable_band → LOW / MEDIUM / HIGH
- demand_spike → True / False

## Routing Logic
- DEFICIT → GRID_OPERATOR_<region>
- LOW efficiency → MAINTENANCE_TEAM
- LOW renewable → SUSTAINABILITY_TEAM
- Demand spike → CONTROL_ROOM

## API
- /health → System status
- /results → Returns processed output.json

## Dashboard
- Region selector
- Decision panel (status + actions)
- Trace panel (input + reasoning)

## Failure Handling
- REJECT → invalid data (e.g., negative values)
- FLAG → deficit condition
- ALLOW → valid data

## Output Contract
Each record includes:
- device_id, timestamp
- status, signals, actions
- trace (input + computed + rules)

## Time-Series Logic
- Demand spike detection using previous timestamp

## Execution

python main.py
uvicorn api.app:app --reload
streamlit run dashboard/app.py

## Why this is better

- But now shows:
  - signals (important for SHAKTI)
  - routing logic (chain-of-command)
  - config-driven system
  - time-series logic

## Notes
- Fully deterministic system (no ML / black-box models)
- Config-driven design ensures scalability and governance
- Modular architecture enables easy integration with APIs and dashboards