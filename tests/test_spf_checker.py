from emailauditor.application.spf_checker import SPFChecker

def test(): assert SPFChecker().has_spf('example.com') is False
