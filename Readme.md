# Predictive Maintenance Engine: An AIOps Approach to Infrastructure Reliability

This project implements a Machine Learning model designed to predict industrial equipment or IT infrastructure failure before it occurs. By moving from reactive monitoring to **Predictive Maintenance (PdM)**, DevOps teams can significantly reduce Mean Time to Recovery (MTTR) and prevent costly outages.

## 🚀 The DevOps Use Case
In a modern CI/CD or Cloud environment, this model acts as the "brain" for a self-healing system. Instead of waiting for a server or container to crash (Reactive), this model analyzes telemetry data (Temperature, Load, Wear) to trigger:
* **Pre-emptive Scaling:** Scaling out resources before a predicted failure.
* **Smart Alerting:** Routing high-probability failure predictions to SRE teams via Slack/PagerDuty.
* **Automated Node Draining:** Safely moving workloads off "at-risk" nodes in Kubernetes.



## 🛠️ Technical Stack
* **Language:** Python 3.x
* **Libraries:** Pandas (Data Processing), Scikit-Learn (Machine Learning)
* **Model:** Random Forest Classifier (chosen for its robustness with non-linear industrial data)
* **Preprocessing:** Standard Scaling for high-variance sensor data

## 📊 Dataset Overview
The model uses the `AI4I 2020 Predictive Maintenance Dataset`, which simulates real-world telemetry:
* **Features:** Air/Process Temperature, Rotational Speed, Torque, and Tool Wear.
* **Target:** `Machine failure` (Binary: 0 for healthy, 1 for failure).

## ⚙️ How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/your-username/predictive-maintenance-aiops.git](https://github.com/your-username/predictive-maintenance-aiops.git)

   Install dependencies:
   pip install pandas scikit-learn
Run the model:
python predictive_model.py

# 📈 Results & Performance
The model utilizes a Random Forest Classifier with 100 estimators to capture complex interactions between sensor readings.

# Key Highlights:
Feature Engineering: Implemented StandardScaler to ensure features like 'Rotational Speed' (1500+) do not statistically overpower 'Temperature' (300).

# Noise Reduction: Dropped non-predictive identifiers (UDI, Product ID) to focus purely on operational telemetry.

🗺️ Roadmap: From Script to Production
[ ] Phase 1: Wrap the model in a FastAPI endpoint.

[ ] Phase 2: Containerize the application using Docker.

[ ] Phase 3: Deploy to Kubernetes and integrate with Prometheus webhooks for real-time inference.