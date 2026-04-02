terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

provider "google" {
  project = "honors-industrial-etl"
  region  = "asia-south1" # Mumbai is best for you in Jalna
}