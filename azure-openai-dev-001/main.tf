terraform {
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}

provider "azurerm" {
  features {}
}

data "azurerm_resource_group" "rg" {
  name     = "rg-cloudtf-dev-001"
}

resource "azurerm_cognitive_account" "ai_foundry" {
  name                = "aifoundrydev001"
  location            = data.azurerm_resource_group.rg.location
  resource_group_name = data.azurerm_resource_group.rg.name

  kind     = "OpenAI"
  sku_name = "S0"

  public_network_access_enabled = true

  identity {
    type = "SystemAssigned"
  }

  tags = {
    environment = "dev"
    project     = "ai-foundry"
  }
}
