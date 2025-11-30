import pytest
from ..services.masumi_client import MasumiClient, MasumiClientError

def test_init_with_api_key():
    c = MasumiClient(base_url="https://example.org/api", api_key="test-key")
    assert c.api_key == "test-key"
    token = c.authenticate()
    assert token == "test-key"

def test_auth_missing():
    c = MasumiClient(base_url="https://example.org/api")
    with pytest.raises(MasumiClientError):
        c.authenticate()
