from emailauditor.application.free_provider_detector import FreeProviderDetector
def test_free():
    assert FreeProviderDetector.is_free("gmail.com")
    assert not FreeProviderDetector.is_free("empresa.com")
