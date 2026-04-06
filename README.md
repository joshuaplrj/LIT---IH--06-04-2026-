# LIT Hackathon - Innovation Hub 2026 (06-04-2026)

## Overview

This repository contains complete, executable solutions for a comprehensive hackathon featuring **40 real-world engineering optimization and AI problems** spanning multiple domains:

- **CSE (Computer Science & Engineering)**: 5 problems
- **Cybersecurity**: 5 problems
- **IT / Cloud & Data**: 5 problems
- **EEE (Electrical & Electronic Engineering)**: 5 problems
- **ECE (Electronics & Communication Engineering)**: 5 problems
- **Mechanical Engineering**: 5 problems
- **AIDS (AI & Data Science)**: 5 problems

## Project Structure

```
.
├── problem_solutions/          # 40 folders, each containing a complete solution
│   ├── 01_CSE_P1_...
│   ├── 02_CSE_P2_...
│   ├── ...
│   └── 40_AIDS_P5_...
├── production_core/            # Core execution framework
├── offline_datasets/           # Real public datasets cached for offline use
├── results/                    # Scorecard, validation results, and metrics
├── requirements.txt            # Python dependencies
├── README_PRODUCTION.md         # Production build and execution guide
├── Judges_Evaluation_Guide.md   # Evaluation criteria and grading rubric
└── Engineering_Problem_Statements.docx  # Full problem descriptions
```

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Build Solutions

Generate executable scaffolds for all 40 problems:

```bash
python build_all_solutions.py
```

### 3. Prepare Datasets

Download and cache all real public datasets for offline use:

```bash
python run_all.py --prepare-data
```

### 4. Run All Solutions

Execute all 40 problem solutions with tests:

```bash
python run_all.py
```

Or run a subset:

```bash
python run_all.py --only CSE_P1 CSE_P2 EEE_P1
```

### 5. Validate Results

Check generated artifacts and metrics:

```bash
python validate_all.py
```

## Output Artifacts

After execution, find results in the `results/` directory:

- **scorecard.csv** — Performance metrics for all 40 problems
- **summary.json** — Aggregated results and statistics
- **validation.csv** — Validation status per problem
- **validation_summary.json** — Validation summary

Each problem folder generates:

- `artifacts/metrics.csv` — Performance data
- `artifacts/metrics.json` — Machine-readable metrics
- `artifacts/profile.png` — Visual numeric profiles
- `artifacts/result.json` — Detailed solution results
- `src/solution.py` — Problem solution implementation
- `tests/test_solution.py` — Unit tests
- `configs/problem_config.json` — Problem-specific configuration
- `configs/pitfall_checks.json` — Known pitfall validation rules

## Problem Categories

### Computer Science & Engineering (CSE)
- **P1**: Adaptive Distributed Graph Neural Network Scheduler
- **P2**: Quantum-Inspired Classical Optimization for NP-Hard Scheduling
- **P3**: Self-Healing Microservice Mesh with Predictive Anomaly Detection
- **P4**: Homomorphic Encryption Based Private Query Engine
- **P5**: Real-Time Multi-Agent Reinforcement Learning Traffic Signal Controller

### Cybersecurity
- **P1**: LLM-Powered Automated Vulnerability Triage Engine
- **P2**: Firmware Rootkit Detection via Hardware Performance Counter Analysis
- **P3**: Zero-Trust Micro-Segmentation Policy Synthesizer
- **P4**: Adversarial ML Attack and Defense on an Intrusion Detection System
- **P5**: Decentralized Identity Credential Revocation Without Ledger Scanning

### IT / Cloud & Data
- **P1**: Self-Optimizing Cloud Cost Governance Platform
- **P2**: Federated Learning Platform for Cross-Organizational Analytics
- **P3**: Intelligent ITSM Ticket Router with Root Cause Clustering
- **P4**: Resilient Multi-Region Data Replication Engine with Consistency Guarantees
- **P5**: AI-Augmented Enterprise Knowledge Graph Builder

### Electrical & Electronic Engineering (EEE)
- **P1**: AI-Driven Adaptive Protection Relay for Microgrid with Renewable Penetration
- **P2**: GaN-Based Bidirectional DC-DC Converter Design for V2G Applications
- **P3**: Stochastic Optimal Power Flow with High Renewable Uncertainty
- **P4**: Digital Twin of a Three-Phase Induction Motor with Predictive Health Monitoring
- **P5**: Wireless Power Transfer System with Foreign Object Detection

### Electronics & Communication Engineering (ECE)
- **P1**: RIS-Aided 5G NR Link Budget Optimizer
- **P2**: Hardware Trojan Detection in FPGA Bitstreams via Side-Channel Signatures
- **P3**: Deep Learning Based OFDM Channel Estimation and Symbol Detection
- **P4**: Neuromorphic Edge Processor for Real-Time Radar Gesture Recognition
- **P5**: Cognitive Radio Dynamic Spectrum Access with Multi-Armed Bandit Learning

### Mechanical Engineering (MECH)
- **P1**: Topology Optimization of a Lightweight Drone Frame Under Multi-Axis Loads
- **P2**: Energy Harvesting from Structural Vibrations with Optimization
- **P3**: Real-Time Thermal Stress Analysis of High-Speed Bearings
- **P4**: AI-Enhanced Friction Stir Welding Parameter Optimization
- **P5**: Predictive Maintenance of CNC Machining Centers Using Vibration Analysis

### AI & Data Science (AIDS)
- **P1**: Federated Learning with Differential Privacy for Healthcare Analytics
- **P2**: Heterogeneous Graph Neural Networks for Cross-Domain Link Prediction
- **P3**: Time-Series Anomaly Detection with Temporal Point Processes
- **P4**: Multi-Modal Foundation Model Fine-Tuning for Domain-Specific Classification
- **P5**: Causal Inference in Complex Observational Healthcare Systems

## Evaluation Criteria

Full evaluation rubric available in [Judges_Evaluation_Guide.md](Judges_Evaluation_Guide.md)

Solutions are evaluated on:

- **Algorithmic correctness** — Accuracy and solution quality
- **Computational efficiency** — Runtime and resource utilization
- **Code quality** — Readability, maintainability, and best practices
- **Test coverage** — Comprehensive unit and integration tests
- **Documentation** — Clear problem understanding and solution explanation
- **Scalability** — Performance on large/realistic datasets

## Dataset Information

Real public datasets are cached in `offline_datasets/`:

- **Business**: Bank marketing dataset
- **Education**: Student performance data
- **Emotion**: Emotion recognition datasets
- **Energy**: Power consumption data
- **ESG**: Environmental, Social, Governance metrics
- **Graphs**: Graph structure networks
- **Health**: Medical and healthcare data
- **Maintenance**: Industrial maintenance records
- **Materials**: Materials science datasets
- **NLP**: Natural language processing corpora
- **Optimization**: Job-shop scheduling benchmarks
- **Power**: Electrical power systems data
- **Quality**: Manufacturing quality control
- **Security**: Cybersecurity datasets
- **Time Series**: Temporal/time-series data
- **Wireless**: Wireless communication metrics

Manifest: [offline_datasets/manifest.json](offline_datasets/manifest.json)

## Configuration & Customization

Each problem includes:

- **problem_config.json** — Problem-specific hyperparameters and settings
- **pitfall_checks.json** — Known pitfalls and validation rules
- **run.py** — Execution entry point

Modify these files to adjust solution behavior or experiment with different approaches.

## Testing

Each problem includes comprehensive tests:

```bash
cd problem_solutions/01_CSE_P1_Adaptive_Distributed_Graph_Neural_Network_Scheduler
python -m pytest tests/test_solution.py -v
```

Or run all tests:

```bash
python run_all.py --test
```

## Dependencies

See [requirements.txt](requirements.txt) for all packages. Key dependencies include:

- Python 3.8+
- NumPy, Pandas, Scikit-learn
- TensorFlow / PyTorch (depending on problem)
- NetworkX, Graph libraries
- Optimization frameworks (Pyomo, CVXpy, etc.)
- Cryptography libraries
- Machine learning and reinforcement learning packages

## Repository Information

- **Date**: April 6, 2026
- **Repository**: https://github.com/joshuaplrj/LIT---IH--06-04-2026-
- **Total Problems**: 40
- **Domains**: 7
- **Framework**: Python 3.8+

## License

This hackathon problem set and solution framework is provided for **educational and evaluation purposes**.

## Support & Documentation

- **Production Guide**: [README_PRODUCTION.md](README_PRODUCTION.md)
- **Evaluation Guide**: [Judges_Evaluation_Guide.md](Judges_Evaluation_Guide.md)
- **Problem Statements**: [Engineering_Problem_Statements.docx](Engineering_Problem_Statements.docx)
- **Individual Problem READMEs**: Each `problem_solutions/*/README.md` contains detailed problem-specific documentation

## Next Steps

1. Install dependencies: `pip install -r requirements.txt`
2. Review the [Judges_Evaluation_Guide.md](Judges_Evaluation_Guide.md) for evaluation criteria
3. Run the production build: `python build_all_solutions.py`
4. Execute all solutions: `python run_all.py`
5. Review results in `results/` directory

---

**Happy solving! 🚀**
