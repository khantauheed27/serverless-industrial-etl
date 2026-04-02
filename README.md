# Serverless Industrial Data Pipeline: Real-Time ETL & Operational Alerting

An event-driven, serverless Data Lakehouse architecture built on Google Cloud Platform (GCP). This pipeline automates the ingestion, cleaning, and partitioning of industrial edge-sensor telemetry while simultaneously triggering sub-second operational alerts for critical hardware anomalies. +1

The entire infrastructure is deployed and managed using Terraform (Infrastructure as Code) to ensure a 100% reproducible and version-controlled environment. +1

---

## 🏗 Architecture

<img width="8192" height="1900" alt="AI4I Dataset Ingestion-2026-04-02-174632" src="https://github.com/user-attachments/assets/1c26c072-c0b2-4698-9387-fed790879d40" />


---

## 🚀 Tech Stack

* Infrastructure as Code: Terraform
* Cloud Storage: Google Cloud Storage (GCS)
* Event Routing: Eventarc (Triggering on GCS finalized events) +1
* Serverless Compute: Cloud Functions Gen 2 (Python 3.10)
* Messaging/Alerting: Pub/Sub
* Data Warehouse: BigQuery (using External Tables and Schema-on-Read)
* Data Processing Libraries: pandas, pyarrow +1

---

## 💡 Key Features

* Event-Driven ETL: Millisecond-latency triggering ensures data is processed the moment it is uploaded. +1

* Automated Data Quality:

  * Duplicate records are automatically dropped.
  * Missing values are filled using Mean Imputation to preserve dataset continuity.
  * Physical outliers exceeding 150 ∘ C are rejected as hardware errors.

* Real-Time Alerting:
  Decouples ETL from operations by publishing valid high-heat events (>100 ∘ C) to a Pub/Sub topic for immediate reaction.

* Big Data Optimization:
  Converts raw CSV to Apache Parquet, achieving ~70% compression (e.g., 1 MB raw reduced to 277 KB). +1

* Hive Partitioning:
  Organizes data by year/month folders, allowing BigQuery to skip irrelevant data and drastically reduce SQL query times. +1

---

## 📊 Dataset

This pipeline is validated using the industry-standard AI4I 2020 Predictive Maintenance Dataset (10,000+ rows). Preprocessing includes mapping Kelvin to Celsius and generating time-series timestamps for partitioning. +1

---

## ⚙️ Setup & Deployment

### 1. Provision Infrastructure (Terraform)

Navigate to the root directory and run:

```bash
terraform init
terraform apply
```

Note: If resources already exist, use terraform import to adopt them into the state file.

---

### 2. Deploy Cloud Function

```bash
gcloud functions deploy industrial-processor \
  --gen2 \
  --runtime=python310 \
  --region=asia-south1 \
  --source=./lambda_code \
  --entry-point=process_industrial_data \
  --trigger-event-filters="type=google.cloud.storage.object.v1.finalized" \
  --trigger-event-filters="bucket=industrial-raw-data-tauheed" \
  --memory=512Mi
```

---

## 🧪 Testing and Verification

### Upload Data:

```bash
gsutil cp ready_for_gcp.csv gs://industrial-raw-data-tauheed/
```

---

### Run Analytics Query:

```sql
SELECT 
    COUNT(*) as total_rows_processed,
    ROUND(AVG(temperature), 2) as avg_temp_celsius,
    MAX(temperature) as max_temp_celsius
FROM `industrial_analytics.cleaned_sensor_data`
```
