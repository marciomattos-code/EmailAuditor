"""
Tests for DomainClassifier.
"""

from emailauditor.application.domain_classifier import DomainClassifier


def test_classify_free_provider() -> None:
    assert DomainClassifier.classify("gmail.com") == "Free Provider"
    assert DomainClassifier.classify("OUTLOOK.COM") == "Free Provider"


def test_classify_government() -> None:
    assert DomainClassifier.classify("gov.br") == "Government"
    assert DomainClassifier.classify("tj.sp.gov.br") == "Government"


def test_classify_education() -> None:
    assert DomainClassifier.classify("university.edu") == "Education"
    assert DomainClassifier.classify("unb.edu.br") == "Education"


def test_classify_corporate() -> None:
    assert DomainClassifier.classify("empresa.com.br") == "Corporate / Other"
    assert DomainClassifier.classify("example.org") == "Corporate / Other"
