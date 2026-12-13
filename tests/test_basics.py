def test_addition():
    assert 2+3 == 5

def test_username_in_list():
    users = ["standard_user","locked_out_user", "problem_user"]
    assert "standard_user" in users
def test_login_data():
    login = {"username" : "standard_user", "password":"secret_sauce"}
    assert login["password"] == "secret_sauce", "password does not match"
