terraform {
  required_version = ">= 1.10.3"

  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = ">= 4.0"
    }
  }
}

provider "azurerm" {
  features {}
}

# Resource Group
resource "azurerm_resource_group" "rg" {
  name     = "rg-cloudtf-dev-001"
  location = "East US2"

  tags = {
    environment = "dev"
    owner       = "cloud-team"
  }
}