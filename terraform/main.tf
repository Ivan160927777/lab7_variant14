terraform {
  required_version = ">= 1.6.0"
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.30"
    }
  }
}

provider "kubernetes" {
  config_path    = pathexpand("~/.kube/config")
  config_context = "kind-gitops-lab"
}

variable "student_id" {
  description = "StudentID."
  type        = string
  default     = "230227"
}

locals {
  namespace = "gitops14"
  slug      = "${var.student_id}-v14"
  labels = {
    "org.bstu.course"   = "RSIOT"
    "org.bstu.variant" = "14"
    "org.bstu.slug"    = local.slug
  }
}

resource "kubernetes_namespace" "stand" {
  metadata {
    name   = local.namespace
    labels = local.labels
  }
}

resource "kubernetes_config_map" "readings" {
  metadata {
    name      = "readings-config"
    namespace = kubernetes_namespace.stand.metadata[0].name
    labels    = local.labels
  }

  data = {
    APP_NAME  = "readings"
    NAMESPACE = local.namespace
    PORT      = "8094"
    REPLICAS  = "2"
    VARIANT   = "14"
  }
}

output "namespace" {
  value = kubernetes_namespace.stand.metadata[0].name
}

output "config_map" {
  value = kubernetes_config_map.readings.metadata[0].name
}
