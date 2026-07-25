from emailauditor.application.role_account_detector import RoleAccountDetector

def test_role_account():
    assert RoleAccountDetector.is_role_account("info@example.com")
    assert RoleAccountDetector.is_role_account("admin@test.org")
    assert not RoleAccountDetector.is_role_account("john@example.com")
