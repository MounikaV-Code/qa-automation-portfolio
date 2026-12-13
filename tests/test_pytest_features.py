import pytest


@pytest.mark.smoke
def test_username(login_data):
    assert login_data["username"] == "standard_user"

@pytest.mark.regression
@pytest.mark.parametrize("user",["standard_user","problem_user","visual_user"])
def test_user_ends_with_user(user):
    assert user.endswith("_user")
