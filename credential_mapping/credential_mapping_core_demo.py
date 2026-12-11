from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Optional, Set, Tuple

AccountKey = Tuple[str, str]


@dataclass
class CredentialMappingDemo:
    """
    Standalone educational demo for the function f : A -> P.

    This is intentionally not a secure password manager.
    It stores plain string values only so the discrete-math ideas
    are easy to inspect: function mapping, injectivity, image size,
    inverse existence, and preimages.
    """

    credentials: Dict[AccountKey, str] = field(default_factory=dict)
    password_to_accounts: Dict[str, Set[AccountKey]] = field(default_factory=dict)

    def add_or_update_credential(self, service: str, username: str, password: str) -> None:
        """Define or redefine f(service, username) = password."""
        key = (service, username)
        old_password = self.credentials.get(key)

        if old_password == password:
            return

        if old_password is not None:
            old_bucket = self.password_to_accounts[old_password]
            old_bucket.remove(key)
            if not old_bucket:
                del self.password_to_accounts[old_password]

        self.credentials[key] = password
        self.password_to_accounts.setdefault(password, set()).add(key)
        self._verify_invariants()

    def lookup_password(self, service: str, username: str) -> Optional[str]:
        """Return f(service, username) if that account exists."""
        return self.credentials.get((service, username))

    def image(self) -> Set[str]:
        """Return f(A), the set of passwords currently used."""
        return set(self.password_to_accounts.keys())

    def is_injective(self) -> bool:
        """Check whether different accounts always map to different passwords."""
        return len(self.image()) == len(self.credentials)

    def list_reused_passwords(self) -> Dict[str, Set[AccountKey]]:
        """
        Return each reused password together with its preimage set.

        A password is reused exactly when its preimage has size > 1.
        """
        return {
            password: set(accounts)
            for password, accounts in self.password_to_accounts.items()
            if len(accounts) > 1
        }

    def preimage(self, password: str) -> Set[AccountKey]:
        """Return f^{-1}({password}), the set of accounts using that password."""
        return set(self.password_to_accounts.get(password, set()))

    def inverse(self, password: str) -> AccountKey:
        """
        Return the single account mapped to a password when a true inverse exists.

        The inverse function f^{-1} : f(A) -> A exists only when the credential
        mapping is injective. If the mapping is not injective, no true inverse
        function exists and a ValueError is raised.
        """
        if not self.is_injective():
            raise ValueError(
                "No inverse function exists because the credential mapping is not injective. "
                "Use preimage(password) instead."
            )

        accounts = self.preimage(password)
        if not accounts:
            raise ValueError(
                f"No inverse value is defined for password {password!r} because it is not in f(A)."
            )

        return next(iter(accounts))

    def _verify_invariants(self) -> None:
        """Raise ValueError if the direct map and reverse index disagree."""
        rebuilt: Dict[str, Set[AccountKey]] = {}

        for account, password in self.credentials.items():
            rebuilt.setdefault(password, set()).add(account)

        if rebuilt != self.password_to_accounts:
            raise ValueError("Reverse index is inconsistent with direct map.")


if __name__ == "__main__":
    demo = CredentialMappingDemo()

    demo.add_or_update_credential("Gmail", "alice", "p1")
    demo.add_or_update_credential("GitHub", "alice", "p2")
    demo.add_or_update_credential("Canvas", "alice", "p1")
    demo.add_or_update_credential("Bank", "alice", "p3")

    print("Direct map:", demo.credentials)
    print("Image f(A):", demo.image())
    print("Lookup (GitHub, alice):", demo.lookup_password("GitHub", "alice"))
    print("Injective?", demo.is_injective())
    print("Reused passwords:", demo.list_reused_passwords())
    print("Preimage of p1:", demo.preimage("p1"))

    try:
        print("Inverse of p2:", demo.inverse("p2"))
    except ValueError as exc:
        print("Inverse error:", exc)
