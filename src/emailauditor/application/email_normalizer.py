from __future__ import annotations

class EmailNormalizer:
    @staticmethod
    def normalize(email:str)->str:
        return email.strip().lower()
