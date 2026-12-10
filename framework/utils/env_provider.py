"""Access to secret values stored in the .env file."""

import os

from dotenv import load_dotenv

load_dotenv()


class EnvProvider:
    """Reads required environment variables and fails fast when one is missing."""

    @staticmethod
    def _require_env(name: str) -> str:
        """Return the value of the variable or raise an error if it is not set."""
        value = os.environ.get(name)
        if not value:
            raise EnvironmentError(f'Missing required environment variable: "{name}". Check your .env file.')
        return value

    @staticmethod
    def test_user() -> str:
        """Return the username of the valid test account."""
        return EnvProvider._require_env("TEST_USER")

    @staticmethod
    def test_password() -> str:
        """Return the password of the valid test account."""
        return EnvProvider._require_env("TEST_PASSWORD")

    @staticmethod
    def invalid_password() -> str:
        """Return a wrong password for the negative login check."""
        return EnvProvider._require_env("INVALID_PASSWORD")
