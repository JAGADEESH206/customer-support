"""Validation utilities."""

import re
from typing import Optional


def validate_email(email: str) -> bool:
    """Validate email format."""
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(pattern, email) is not None


def validate_phone(phone: str) -> bool:
    """Validate phone number format (basic validation)."""
    pattern = r"^\+?[1-9]\d{1,14}$"
    return re.match(pattern, phone) is not None


def validate_priority(priority: str) -> bool:
    """Validate ticket priority."""
    valid_priorities = ["low", "medium", "high", "urgent"]
    return priority.lower() in valid_priorities


def validate_status(status: str) -> bool:
    """Validate ticket status."""
    valid_statuses = ["open", "in_progress", "resolved", "escalated", "closed"]
    return status.lower() in valid_statuses