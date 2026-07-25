from emailauditor.application.government_domain_detector import GovernmentDomainDetector

def test(): assert GovernmentDomainDetector.is_government('gov.br')
