"""
Role account detection.
"""

from __future__ import annotations


class RoleAccountDetector:
    PREFIXES = {
        "admin","administrator","contact","contato","finance","financeiro",
        "help","info","marketing","noreply","no-reply","rh","sales","suporte",
        "support","webmaster"
    }

    @classmethod
    def is_role_account(cls, email: str) -> bool:
        if "@" not in email:
            return False
        return email.split("@",1)[0].lower() in cls.PREFIXES
