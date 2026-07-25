from emailauditor.application.dmarc_checker import DMARCChecker

def test(): assert DMARCChecker().has_dmarc('example.com') is False
