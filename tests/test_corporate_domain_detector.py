from emailauditor.application.corporate_domain_detector import CorporateDomainDetector

def test(): assert CorporateDomainDetector.is_corporate('empresa.com')
