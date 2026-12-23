
terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 7.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

# Artifact Registry repository
resource "google_artifact_registry_repository" "agent_repo" {
  project       = var.project_id
  location      = var.region
  repository_id = var.repository_name
  description   = "Docker images for Activity 4B Agentic AI"
  format        = "DOCKER"
}

# Secret Manager secret container.
# The actual API key will be added separately after deployment access
# is restored. Never put secret values in Terraform.
resource "google_secret_manager_secret" "anthropic_api_key" {
  project   = var.project_id
  secret_id = "activity-4b-anthropic-api-key"

  replication {
    auto {}
  }
}

# Dedicated Cloud Run runtime service account
resource "google_service_account" "agent_runtime" {
  project      = var.project_id
  account_id   = "activity-4b-agent-runtime"
  display_name = "Activity 4B Agent Runtime"
}

# Allow runtime identity to read only the required secret
resource "google_secret_manager_secret_iam_member" "secret_access" {
  project   = var.project_id
  secret_id = google_secret_manager_secret.anthropic_api_key.secret_id
  role      = "roles/secretmanager.secretAccessor"
  member    = "serviceAccount:${google_service_account.agent_runtime.email}"
}

# Cloud Run service
resource "google_cloud_run_v2_service" "agent" {
  project  = var.project_id
  name     = var.service_name
  location = var.region

  deletion_protection = true

  template {
    service_account = google_service_account.agent_runtime.email
    timeout         = "30s"

    scaling {
      max_instance_count = 3
    }

    containers {
      image = "${var.region}-docker.pkg.dev/${var.project_id}/${var.repository_name}/${var.image_name}:${var.image_tag}"

      ports {
        container_port = 8080
      }

      env {
        name  = "ANTHROPIC_MODEL"
        value = var.anthropic_model
      }

      env {
        name = "ANTHROPIC_API_KEY"

        value_source {
          secret_key_ref {
            secret  = google_secret_manager_secret.anthropic_api_key.secret_id
            version = "latest"
          }
        }
      }

      resources {
        limits = {
          cpu    = "1"
          memory = "512Mi"
        }
      }
    }
  }

  depends_on = [
    google_secret_manager_secret_iam_member.secret_access
  ]
}
