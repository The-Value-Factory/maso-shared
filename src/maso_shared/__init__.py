"""
maso-shared - Shared utilities for MASO applications

This package provides shared functionality for:
- Knowledge Base search and context generation
- Tenant configuration
- Common utilities
- Framework-neutral security primitives
"""

from .kb import (
    # Search
    KBSearchEngine,
    get_search_engine,
    
    # Service facade
    KnowledgeService,
    create_knowledge_service,
    
    # Query analysis
    QueryAnalyzer,
    analyze_query,
    detect_categories,
    
    # Context modules
    ContextModule,
    OrganisationModule,
    OpeningHoursModule,
    ArrangementsModule,
    FavoriteArrangementsModule,
    FAQModule,
    SearchResultsModule,
    KidsModule,
    BedrijfModule,
    ActivityPricingModule,
    get_default_modules,
    
    # Types
    QuerySignals,
    SearchResult,
)

from .config import (
    BaseTenantConfig,
    TenantConfigStatic,
)

from .security import (
    AesGcmSecretBox,
    AuthClaimsError,
    BackupCode,
    MfaChallengePurpose,
    MfaMethod,
    auth_version_from_claims,
    auth_version_matches,
    generate_backup_codes,
    generate_opaque_token,
    normalize_backup_code,
    opaque_token_digest,
    opaque_token_expires_at,
    opaque_token_is_valid,
    opaque_token_matches,
    sha256_digest,
    sha512_digest,
    totp_provisioning_uri,
    validate_auth_claims,
    verify_totp,
)

__version__ = "0.5.0"
__all__ = [
    # KB
    "KBSearchEngine",
    "get_search_engine",
    "KnowledgeService",
    "create_knowledge_service",
    "QueryAnalyzer",
    "analyze_query",
    "detect_categories",
    # Modules
    "ContextModule",
    "OrganisationModule",
    "OpeningHoursModule",
    "ArrangementsModule",
    "FavoriteArrangementsModule",
    "FAQModule",
    "SearchResultsModule",
    "KidsModule",
    "BedrijfModule",
    "ActivityPricingModule",
    "get_default_modules",
    # Types
    "QuerySignals",
    "SearchResult",
    # Config
    "BaseTenantConfig",
    "TenantConfigStatic",
    # Security
    "AesGcmSecretBox",
    "AuthClaimsError",
    "BackupCode",
    "MfaChallengePurpose",
    "MfaMethod",
    "auth_version_from_claims",
    "auth_version_matches",
    "generate_backup_codes",
    "generate_opaque_token",
    "normalize_backup_code",
    "opaque_token_digest",
    "opaque_token_expires_at",
    "opaque_token_is_valid",
    "opaque_token_matches",
    "sha256_digest",
    "sha512_digest",
    "totp_provisioning_uri",
    "validate_auth_claims",
    "verify_totp",
]
