from emailauditor.application.typo_detector import TypoDetector

def test_typo():
    assert TypoDetector.suggestion("gmai.com")=="gmail.com"
    assert TypoDetector.suggestion("hotnail.com")=="hotmail.com"
    assert TypoDetector.suggestion("example.com") is None
