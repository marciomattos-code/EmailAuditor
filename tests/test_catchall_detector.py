from emailauditor.application.catchall_detector import CatchAllDetector

def test(): assert CatchAllDetector().detect('example.com') is False
