from emailauditor.application.domain_report_builder import DomainReportBuilder
from emailauditor.application.email_validator import ValidationResult
def test_builder():
    r=[ValidationResult("a@gmail.com",True,"a@gmail.com",None)]
    assert DomainReportBuilder.build(r)[0][0]=="gmail.com"
