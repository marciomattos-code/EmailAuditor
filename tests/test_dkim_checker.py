from emailauditor.application.dkim_checker import DKIMChecker

def test(): assert DKIMChecker().has_dkim('example.com') is False
