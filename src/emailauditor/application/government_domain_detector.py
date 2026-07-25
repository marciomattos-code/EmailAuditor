class GovernmentDomainDetector:
    @staticmethod
    def is_government(domain:str)->bool:
        return domain.endswith(".gov") or domain.endswith(".gov.br")
