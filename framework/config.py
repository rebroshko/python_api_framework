import os
from dataclasses import dataclass, field


DEFAULT_BASE_URI = "https://jsonplaceholder.typicode.com"


@dataclass
class AppConfig:
    """Application configuration for API tests."""

    base_uri: str
    verify_ssl: bool = True
    default_headers: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.default_headers:
            self.default_headers = {"Accept": "application/json", "Content-Type": "application/json"}


def load_config() -> AppConfig:
    """
    Load settings from environment variables.
    """
    base_uri = os.getenv("BASE_URI", DEFAULT_BASE_URI).rstrip("/")
    return AppConfig(base_uri=base_uri)
