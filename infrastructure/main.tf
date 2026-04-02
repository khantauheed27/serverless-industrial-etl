# 1. Google Cloud Storage Buckets
resource "google_storage_bucket" "raw_zone" {
  name          = "industrial-raw-data-tauheed"
  location      = "ASIA-SOUTH1"
  force_destroy = true
}

resource "google_storage_bucket" "processed_zone" {
  name          = "industrial-processed-data-tauheed"
  location      = "ASIA-SOUTH1"
  force_destroy = true
}

resource "google_storage_bucket" "quarantine_zone" {
  name          = "industrial-quarantine-tauheed"
  location      = "ASIA-SOUTH1"
  force_destroy = true
}

# 2. Service Account for our Python Function
resource "google_service_account" "function_sa" {
  account_id   = "etl-function-sa"
  display_name = "ETL Function Service Account"
}

# Create the BigQuery Dataset
resource "google_bigquery_dataset" "industrial_dataset" {
  dataset_id  = "industrial_analytics"
  project     = "honors-industrial-etl"
  location    = "asia-south1"
}

# Automate the External Table with Hive Partitioning
resource "google_bigquery_table" "cleaned_sensor_data" {
  dataset_id          = google_bigquery_dataset.industrial_dataset.dataset_id
  table_id            = "cleaned_sensor_data"
  project             = "honors-industrial-etl"
  deletion_protection = false # Allows you to easily delete and recreate

  external_data_configuration {
    autodetect    = true
    source_format = "PARQUET"
    source_uris   = ["gs://industrial-processed-data-tauheed/*"]

    hive_partitioning_options {
      mode              = "AUTO"
      source_uri_prefix = "gs://industrial-processed-data-tauheed/"
    }
  }
}