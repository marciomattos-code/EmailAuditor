"""
Common email domain typo detection.
"""

from __future__ import annotations


class TypoDetector:
    COMMON_TYPOS = {
        "gmai.com":"gmail.com",
        "gmail.con":"gmail.com",
        "hotnail.com":"hotmail.com",
        "outlok.com":"outlook.com",
        "yahho.com":"yahoo.com",
    }

    @classmethod
    def suggestion(cls, domain:str)->str|None:
        return cls.COMMON_TYPOS.get(domain.lower())
