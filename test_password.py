import pytest
from pytest_bdd import scenarios, given, when, then, parsers

from app import check_password_strength


def test_returns_required_on_empty():
	assert check_password_strength("") == "Password required"


def test_returns_weak_when_length8_upper_and_digit():
	assert check_password_strength("Abcdefg1") == "Weak password"


@pytest.mark.parametrize(
	"password",
	[
		"Abc1",         
		"abcdefg1",      
		"Abcdefgh",      
	],
)
def test_returns_invalid_for_other_cases(password):
	assert check_password_strength(password) == "Invalid password"


scenarios("password.feature")


@pytest.fixture
def context():
	return {}


@given(parsers.re(r'^que ingreso la contraseña ".*"$'))
def given_password(context, password):
	context["password"] = password


@pytest.fixture
def password(_pytest_bdd_example):
	# Map Scenario Outline example value into a fixture so it is available to steps
	return _pytest_bdd_example.get("password", "")


@when("valido la contraseña")
def when_validate(context):
	context["resultado"] = check_password_strength(context["password"])


@then(parsers.parse('el resultado debe ser "{esperado}"'))
def then_result(context, esperado):
	assert context["resultado"] == esperado

