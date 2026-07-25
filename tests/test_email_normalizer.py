from emailauditor.application.email_normalizer import EmailNormalizer
def test_normalize():
    assert EmailNormalizer.normalize(" User@Example.COM ")=="user@example.com"
