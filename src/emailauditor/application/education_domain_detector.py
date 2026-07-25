class EducationDomainDetector:
    @staticmethod
    def is_education(domain:str)->bool:
        return domain.endswith(".edu") or domain.endswith(".edu.br")
