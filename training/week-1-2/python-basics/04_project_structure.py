"""
Demo project structure follow PEP8.

Cấu trúc thư mục này minh họa cách tổ chức một Python project chuẩn.
"""

# Đây là một module mẫu theo chuẩn PEP8
# Tất cả imports cùng level được nhóm lại

# Standard library imports
import os
import sys
from datetime import datetime
from typing import Optional

# Constants - SCREAMING_SNAKE_CASE
MAX_RETRIES: int = 3
DEFAULT_TIMEOUT: int = 30
APP_NAME: str = "MyApplication"


# Classes - PascalCase
class UserAccount:
    """Represents a user account in the system.

    Attributes:
        username: The user's unique identifier.
        email: The user's email address.
        is_active: Whether the account is active.
    """

    def __init__(self, username: str, email: str) -> None:
        """Initialize a new UserAccount.

        Args:
            username: The user's unique identifier.
            email: The user's email address.
        """
        self.username = username
        self.email = email
        self.is_active = True
        self._created_at = datetime.utcnow()  # Private attribute

    def deactivate(self) -> None:
        """Deactivate the user account."""
        self.is_active = False

    def get_display_name(self) -> str:
        """Return the display name for the user.

        Returns:
            The username formatted for display.
        """
        return f"@{self.username}"


# Functions - snake_case
def calculate_total(items: list[float], tax_rate: float = 0.1) -> float:
    """Calculate total price with tax.

    Args:
        items: List of item prices.
        tax_rate: Tax rate as decimal (default: 0.1 = 10%).

    Returns:
        Total price including tax.

    Raises:
        ValueError: If tax_rate is negative.
    """
    if tax_rate < 0:
        raise ValueError("Tax rate cannot be negative")

    subtotal = sum(items)
    return subtotal * (1 + tax_rate)


def format_currency(amount: float, currency: str = "VND") -> str:
    """Format amount as currency string.

    Args:
        amount: The amount to format.
        currency: Currency code (default: VND).

    Returns:
        Formatted currency string.
    """
    return f"{amount:,.0f} {currency}"


# Private function - starts with underscore
def _validate_email(email: str) -> bool:
    """Validate email format (private helper).

    Args:
        email: Email address to validate.

    Returns:
        True if valid, False otherwise.
    """
    return "@" in email and "." in email


def main() -> None:
    """Main entry point of the application."""
    print(f"Running {APP_NAME}")
    print(f"Max retries: {MAX_RETRIES}")
    print(f"Default timeout: {DEFAULT_TIMEOUT}s")

    # Create user
    user = UserAccount("john_doe", "john@example.com")
    print(f"\nUser: {user.get_display_name()}")
    print(f"Email: {user.email}")
    print(f"Active: {user.is_active}")

    # Calculate total
    prices = [100.0, 250.0, 75.0]
    total = calculate_total(prices)
    print(f"\nTotal: {format_currency(total)}")


if __name__ == "__main__":
    main()
