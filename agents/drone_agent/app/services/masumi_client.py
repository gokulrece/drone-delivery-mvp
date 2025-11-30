"""
Minimal Masumi HTTP client wrapper.

Replace endpoints / auth logic as needed for the real Masumi network.
This wrapper supports:
- simple token-based auth (API key or client credentials)
- inference POST to /inference (example)
"""

import time
import logging
from typing import Optional, Dict, Any
import requests
from . import __name__ as _pkg
from ..config.settings import settings

logger = logging.getLogger("masumi_client")
logger.setLevel(logging.INFO)

class MasumiClientError(Exception):
    pass

class MasumiClient:
    def __init__(self, base_url: str, auth_url: Optional[str] = None, api_key: Optional[str] = None, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.auth_url = auth_url
        self.api_key = api_key
        self._token: Optional[str] = None
        self.timeout = timeout

    def _headers(self) -> Dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["x-api-key"] = self.api_key
        if self._token:
            headers["Authorization"] = f"Bearer {self._token}"
        return headers

    def authenticate(self, client_id: Optional[str] = None, client_secret: Optional[str] = None) -> str:
        """
        Minimal authenticate: either set token from env (api_key) or do a client credential call.
        Replace this with real Masumi auth flow.
        """
        if self.api_key:
            self._token = self.api_key
            return self._token

        if not self.auth_url or not client_id or not client_secret:
            raise MasumiClientError("No auth method available. Provide api_key or client credentials.")

        payload = {
            "client_id": client_id,
            "client_secret": client_secret,
            "grant_type": "client_credentials"
        }
        try:
            resp = requests.post(self.auth_url, json=payload, timeout=self.timeout)
            resp.raise_for_status()
            data = resp.json()
            token = data.get("access_token")
            if not token:
                raise MasumiClientError("No access_token in auth response")
            self._token = token
            return token
        except requests.RequestException as e:
            raise MasumiClientError(f"auth failed: {e}") from e

    def infer(self, model: str, prompt: str, inputs: Optional[Dict[str, Any]] = None, timeout: Optional[int] = None) -> Dict[str, Any]:
        """
        Minimal inference wrapper. POST to {base_url}/inference
        """
        url = f"{self.base_url}/inference"
        body = {
            "model": model,
            "prompt": prompt,
            "inputs": inputs or {}
        }
        try:
            resp = requests.post(url, json=body, headers=self._headers(), timeout=timeout or self.timeout)
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException as e:
            logger.exception("masumi inference failed")
            raise MasumiClientError(str(e)) from e
