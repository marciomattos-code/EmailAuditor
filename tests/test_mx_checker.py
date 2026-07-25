from emailauditor.application.mx_checker import MXChecker

def test(): assert MXChecker().has_mx('example.com') is False
