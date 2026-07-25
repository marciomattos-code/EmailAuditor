from emailauditor.application.domain_extractor import DomainExtractor
def test_extract():
    assert DomainExtractor.extract("A@Example.COM")=="example.com"
    assert DomainExtractor.extract("abc") is None
