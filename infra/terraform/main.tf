// Terraform skeleton for provisioning cloud infra (GKE/EKS/AKS)
// This file is intentionally minimal — fill providers and resources per your cloud.

terraform {
  required_version = ">= 1.3.0"
}

// Example (commented): Google provider and GKE cluster
// provider "google" {
//   project = var.project
//   region  = var.region
// }

// resource "google_container_cluster" "primary" {
//   name     = var.cluster_name
//   location = var.region
//   initial_node_count = 1
//   node_config {
//     machine_type = "e2-medium"
//   }
// }

// Example (commented): AWS provider and EKS cluster
// provider "aws" {
//   region = var.region
// }

// module "eks" {
//   source          = "terraform-aws-modules/eks/aws"
//   cluster_name    = var.cluster_name
//   cluster_version = "1.27"
//   subnets         = var.subnets
//   vpc_id          = var.vpc_id
// }

// NOTE: Most teams will create the cluster via cloud-managed service or use a managed k8s module.
