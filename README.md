# Seismic-IoT Alert System

![Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python)
![TensorFlow](https://img.shields.io/badge/ML-TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow)
![IoT](https://img.shields.io/badge/Hardware-IoT_Sensors-black?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Code Style](https://img.shields.io/badge/Code%20Style-Black-000000?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Case_Study-blue?style=for-the-badge)

## 📌 Business Case
**SeismicAI** provides real-time earthquake early warning solutions. This project represents the core logic used to integrate **hardware sensors** with **cloud-based predictive analytics**, a system deployed for clients like **BBVA**.

**Impact:**
- **Response Time:** Reduced critical alert latency by **80%** via edge computing.
- **Safety:** Automated shutdown triggers for elevators and gas lines during seismic events.
- **Scale:** Architecture supports 1,000+ distributed sensor nodes.

## ⚙️ Technical Architecture
1.  **Ingest:** Reads high-frequency accelerometer data (mocked).
2.  **Process:** Applies a P-Wave detection algorithm to identify seismic signatures.
3.  **Act:** Triggers an alert callback if the magnitude threshold is breached.

## 🚀 How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the simulation
python main.py
```

## 💻 Code Snippet
*P-Wave Detection Logic:*

```python
def analyze_wave(data_stream):
    # Detect sudden amplitude spike indicative of P-Wave arrival
    threshold = 2.5
    for i, reading in enumerate(data_stream):
        if abs(reading) > threshold:
            timestamp = datetime.now()
            trigger_alert(level="CRITICAL", time=timestamp)
            return True
    return False
```

## 💡 Why I Built This
Leading the technical integration for SeismicAI required proving to enterprise clients that our IoT solution was robust. I developed this simulation to stress-test our alert protocols before physical deployment.