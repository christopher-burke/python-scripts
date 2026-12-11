#!/usr/bin/env python3
"""Class-based random password generator using secrets and string."""

from __future__ import annotations

import secrets
import string
import sys

ALPHABET = string.ascii_letters + string.digits + string.punctuation


class RandomPassword:
    """RandomPassword class."""

    def __init__(self, length: int = 20) -> None:
        """Initialize the password generator with a non-negative length."""
        if length < 0:
            raise ValueError("Password length must be non-negative.")
        self.length = length

    def password_gen(self) -> str:
        """Generate a cryptographically secure random password."""
        return "".join(secrets.choice(ALPHABET) for _ in range(self.length))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        rp = RandomPassword(int(sys.argv[1]))
    else:
        rp = RandomPassword()
    print(rp.password_gen())
