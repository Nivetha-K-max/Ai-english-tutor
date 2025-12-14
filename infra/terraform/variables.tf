variable "project" {
  type        = string
  description = "Cloud project or account id"
}

variable "region" {
  type        = string
  description = "Region for cluster"
  default     = "us-central1"
}

variable "cluster_name" {
  type        = string
  description = "Kubernetes cluster name"
  default     = "ai-english-tutor-cluster"
}
