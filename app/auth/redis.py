# Redis disabled for Module 14 — stubbed functions for compatibility with Python 3.13
# These no-op functions allow JWT blacklist code to run without aioredis.

def add_to_blacklist(jti: str, exp: int = None):
    """Pretend to add token to blacklist (no operation)."""
    return True

def is_blacklisted(jti: str) -> bool:
    """Pretend no tokens are blacklisted."""
    return False
