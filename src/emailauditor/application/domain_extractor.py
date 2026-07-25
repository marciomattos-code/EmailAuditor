from __future__ import annotations

class DomainExtractor:
    @staticmethod
    def extract(email:str)->str|None:
        if "@" not in email:
            return None
        return email.rsplit("@",1)[1].lower().strip()
