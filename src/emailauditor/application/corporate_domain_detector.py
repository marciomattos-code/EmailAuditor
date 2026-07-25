from emailauditor.application.free_provider_detector import FreeProviderDetector
class CorporateDomainDetector:
    @staticmethod
    def is_corporate(domain:str)->bool:
        return not FreeProviderDetector.is_free(domain)
