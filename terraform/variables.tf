
variable "project_id" {
  description = "Google Cloud project ID"
  type        = string
  default     = "activity-4a-secure-ml-ci-cd"
}

variable "region" {
  description = "Google Cloud deployment region"
  type        = string
  default     = "asia-south1"
}

variable "repository_name" {
  description = "Artifact Registry Docker repository"
  type        = string
  default     = "activity-4b-agent"
}

variable "service_name" {
  description = "Cloud Run service name"
  type        = string
  default     = "activity-4b-agent"
}

variable "image_name" {
  description = "Docker image name"
  type        = string
  default     = "agent"
}

variable "image_tag" {
  description = "Docker image tag"
  type        = string
  default     = "latest"
}

variable "anthropic_model" {
  description = "Anthropic model identifier"
  type        = string
  default     = "claude-sonnet-4-5"
}
