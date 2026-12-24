from unittest.mock import Mock

def test_mock_returns_configured_value():
    mock = Mock()
    mock.get_data.return_value = "fake data"
    assert mock.get_data() == "fake data"

def test_mock_accepts_any_call():
    mock = Mock()
    mock.anything()
    mock.whatever(1, 2, 3)

def test_mock_attributes():
    mock = Mock()
    mock.name = "TestUser"
    assert mock.name == "TestUser"
#What's happening?
# 1. Create a mock object.
# 2. Define what should be returned when get_data() is called.
# 3. Call get_data().
# 4. Verify that the configured value is returned.
# Key idea: A mock can imitate the behavior of a real method
# without implementing any actual logic.