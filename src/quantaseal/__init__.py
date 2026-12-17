"""QuantaSeal Python SDK - Universal Quantum-Safe Security Middleware.

Usage:
    from quantaseal import QuantaSeal

    qs = QuantaSeal(base_url="https://api.quantaseal.io", api_key="qsk_live_...")

    # Encrypt
    result = qs.encrypt(b"secret data")

    # Decrypt
    plaintext = qs.decrypt(result.envelope)

    # Sign
    signed = qs.sign(b"message to sign")

    # Verify
    checked = qs.verify(b"message to sign", signed.signature, signed.hmac_signature, signed.public_key)

    # Vault
    entry_id = qs.vault.seal("aws", "aws_credentials", {"access_key": "...", "secret_key": "..."})
    creds = qs.vault.unseal(entry_id)

    # Integrations, then an operation through one
    integration = qs.proxy.create_integration(
        "CRM", "hubspot", config={"access_token": "..."}, allowed_operations=["read"]
    )
    answer = qs.proxy.execute(integration["id"], "read", {})

    # Compliance evidence
    report_pdf = qs.compliance.generate_report("soc2")

    # Also: billing, security events, tokenize, mft, sync, workflows, files,
    # metrics, webhooks, settings, discovery and mappings.

Async usage:
    from quantaseal import AsyncQuantaSeal

    async with AsyncQuantaSeal(base_url="...", api_key="...") as qs:
        result = await qs.encrypt(b"secret data")
"""

from quantaseal._version import __version__
from quantaseal.client import AsyncQuantaSeal, QuantaSeal
from quantaseal.exceptions import (
    AuthenticationError,
    QuantaSealError,
    RateLimitError,
    ServerError,
    ValidationError,
    VaultError,
)
from quantaseal.models import (
    DecryptResult,
    EncryptResult,
    SignResult,
    VaultEntry,
    VaultRotateResult,
    VaultUnsealResult,
    VerifyResult,
)
from quantaseal.resources.billing import AsyncBilling, Billing
from quantaseal.resources.compliance import AsyncCompliance, Compliance
from quantaseal.resources.discovery import AsyncDiscovery, Discovery
from quantaseal.resources.encryption import AsyncEncryption, Encryption
from quantaseal.resources.files import AsyncFiles, Files
from quantaseal.resources.mappings import AsyncMappings, Mappings
from quantaseal.resources.metrics import AsyncMetrics, Metrics
from quantaseal.resources.mft import MFT, AsyncMFT
from quantaseal.resources.proxy import AsyncProxy, Proxy
from quantaseal.resources.security import AsyncSecurity, Security
from quantaseal.resources.settings import AsyncSettings, Settings
from quantaseal.resources.sync import AsyncSync, Sync
from quantaseal.resources.tokenize import AsyncTokenize, Tokenize
from quantaseal.resources.vault import AsyncVault, Vault
from quantaseal.resources.webhooks import AsyncWebhooks, Webhooks
from quantaseal.resources.workflows import AsyncWorkflows, Workflows

__all__ = [
    # Clients
    "QuantaSeal",
    "AsyncQuantaSeal",
    # Models
    "EncryptResult",
    "DecryptResult",
    "SignResult",
    "VerifyResult",
    "VaultEntry",
    "VaultUnsealResult",
    "VaultRotateResult",
    # Exceptions
    "QuantaSealError",
    "AuthenticationError",
    "ValidationError",
    "RateLimitError",
    "ServerError",
    "VaultError",
    # Resource classes (sync)
    "Encryption",
    "Vault",
    "Proxy",
    "Compliance",
    "Billing",
    "Security",
    "Tokenize",
    "MFT",
    "Sync",
    "Workflows",
    "Files",
    "Metrics",
    "Webhooks",
    "Settings",
    "Discovery",
    "Mappings",
    # Resource classes (async)
    "AsyncEncryption",
    "AsyncVault",
    "AsyncProxy",
    "AsyncCompliance",
    "AsyncBilling",
    "AsyncSecurity",
    "AsyncTokenize",
    "AsyncMFT",
    "AsyncSync",
    "AsyncWorkflows",
    "AsyncFiles",
    "AsyncMetrics",
    "AsyncWebhooks",
    "AsyncSettings",
    "AsyncDiscovery",
    "AsyncMappings",
    # Version
    "__version__",
]
