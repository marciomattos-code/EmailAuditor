from emailauditor.application.email_statistics import EmailStatistics
from emailauditor.application.email_validator import ValidationResult
def test_summary():
    r=[ValidationResult("a",True,"a",None),ValidationResult("b",False,None,"x")]
    s=EmailStatistics.summary(r)
    assert s["valid"]==1 and s["invalid"]==1
