from emailauditor.application.education_domain_detector import EducationDomainDetector

def test(): assert EducationDomainDetector.is_education('unb.edu.br')
