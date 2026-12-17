"""Resource classes, one per part of the API."""

from quantaseal.resources.billing import AsyncBilling, Billing
from quantaseal.resources.compliance import AsyncCompliance, Compliance
from quantaseal.resources.discovery import AsyncDiscovery, Discovery
from quantaseal.resources.encryption import AsyncEncryption, Encryption
from quantaseal.resources.files import AsyncFiles, Files
from quantaseal.resources.mappings import AsyncMappings, Mappings
from quantaseal.resources.metrics import AsyncMetrics, Metrics
from quantaseal.resources.mft import AsyncMFT, MFT
from quantaseal.resources.proxy import AsyncProxy, Proxy
from quantaseal.resources.security import AsyncSecurity, Security
from quantaseal.resources.settings import AsyncSettings, Settings
from quantaseal.resources.sync import AsyncSync, Sync
from quantaseal.resources.tokenize import AsyncTokenize, Tokenize
from quantaseal.resources.vault import AsyncVault, Vault
from quantaseal.resources.webhooks import AsyncWebhooks, Webhooks
from quantaseal.resources.workflows import AsyncWorkflows, Workflows

__all__ = [
    "Billing",
    "Compliance",
    "Discovery",
    "Encryption",
    "Files",
    "MFT",
    "Mappings",
    "Metrics",
    "Proxy",
    "Security",
    "Settings",
    "Sync",
    "Tokenize",
    "Vault",
    "Webhooks",
    "Workflows",
    "AsyncBilling",
    "AsyncCompliance",
    "AsyncDiscovery",
    "AsyncEncryption",
    "AsyncFiles",
    "AsyncMFT",
    "AsyncMappings",
    "AsyncMetrics",
    "AsyncProxy",
    "AsyncSecurity",
    "AsyncSettings",
    "AsyncSync",
    "AsyncTokenize",
    "AsyncVault",
    "AsyncWebhooks",
    "AsyncWorkflows",
]
