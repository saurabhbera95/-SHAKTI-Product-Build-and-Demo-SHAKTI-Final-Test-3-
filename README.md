# -SHAKTI-Product-Build-and-Demo-SHAKTI-Final-Test-3-
# SHAKTI Energy Intelligence Pipeline

A deterministic, config-driven pipeline for energy grid monitoring and decision support.  
Built following TANTRA principles (no ML black-box usage).



## 🚀 Overview
The system processes multi-device time-series energy data to generate:

- Grid-level signals (DEFICIT / SURPLUS / BALANCED)
  
- Efficiency & renewable bands
  
- Demand spike detection

- Role-based routing actions



## 🏗️ Architecture

Data → Validation → Metrics → Signals → Routing → Output (JSON)

- **Ingestion**: CSV-based multi-device time-series data  
- **Validation**: ALLOW / FLAG / REJECT with reasons  
- **Signals**: Grid intelligence (not device-level alerts)  
- **Routing**: Region + role-based decision mapping  
- **Trace**: Full input + computed + reasoning  

##  Configuration
All thresholds are externalized in:


config/config.json

Ensures scalability and governance (no hardcoding).

## 📦 Project Structure

shakti_system/

├── src/ # Core pipeline modules

├── config/ # Config-driven rules

├── data/ # Input dataset

├── api/ # FastAPI endpoints

├── dashboard/ # Streamlit UI

├── main.py # Entry point

├── output.json # Generated results

└── REVIEW_PACKET.md

## API Endpoints

/health → System status

/results → Returns pipeline output

## Dashboard

Region selector

Decision panel (status + actions)

Trace panel (full reasoning)

## Failure Handling
REJECT → Invalid data (e.g., negative supply)

FLAG → Deficit condition

ALLOW → Valid data

## Output Format

Each record contains:

device_id, timestamp

status

signals

actions

trace (input + computed + rules)

## Key Highlights

Deterministic logic (no ML)

Config-driven thresholds

Time-series spike detection

Modular & scalable architecture

Integration-ready (API + Dashboard)

## This project delivers a production-ready pipeline for energy intelligence using deterministic logic.With modular architecture and external configuration, it is designed for scalability and seamless integration.
