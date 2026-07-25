from __future__ import annotations

class FreeProviderDetector:
    DOMAINS={"gmail.com","outlook.com","hotmail.com","yahoo.com","icloud.com","proton.me"}
    @classmethod
    def is_free(cls,domain:str)->bool:
        return domain.lower() in cls.DOMAINS
