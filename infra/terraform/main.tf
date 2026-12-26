terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.35"
    }
  }
}
variable "kubeconfig" {
  type    = string
  default = "~/.kube/config"
}
provider "kubernetes" {
  config_path = pathexpand(var.kubeconfig)
}
resource "kubernetes_namespace_v1" "fleetai" {
  metadata {
    name = "fleetai-demo"
  }
}
output "namespace" {
  value = kubernetes_namespace_v1.fleetai.metadata[0].name
}
