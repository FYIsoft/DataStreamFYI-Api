from __future__ import annotations

import os
from typing import Any, Dict, Generator, Optional

import requests
from dotenv import load_dotenv


class DataStreamError(Exception):
    def __init__(self, message: str, status_code: Optional[int] = None, details: Any = None):
        super().__init__(message)
        self.status_code = status_code
        self.details = details


class DataStreamClient:
    """Simple client for the DataStream FYI API.

    Auth headers per swagger securitySchemes:
    - x-api-key (ApiKey)
    - x-api-tenantid (TenantId)
    """

    def __init__(
        self,
        base_url: str,
        api_key: str,
        tenant_id: str,
        *,
        timeout: float = 30.0,
        session: Optional[requests.Session] = None,
    ) -> None:
        if not base_url:
            raise DataStreamError("API base URL is required. Set API_BASE_URL or pass base_url.")
        if not api_key:
            raise DataStreamError("API key is required. Set API_KEY or pass api_key.")
        if not tenant_id:
            raise DataStreamError("Tenant ID is required. Set TENANT_ID or pass tenant_id.")

        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._session = session or requests.Session()
        self._headers = {
            "x-api-key": api_key,
            "x-api-tenantid": tenant_id,
            "Accept": "application/json",
            "User-Agent": "DataStreamFYI-Python-Client/0.1",
        }

    @classmethod
    def from_env(
        cls,
        *,
        base_url: Optional[str] = None,
        api_key: Optional[str] = None,
        tenant_id: Optional[str] = None,
        timeout: float = 30.0,
    ) -> "DataStreamClient":
        """Load configuration from environment/.env and return a configured client."""
        load_dotenv()  # Safe if no .env present
        base_url = base_url or os.getenv("API_BASE_URL") or os.getenv("DATASTREAM_BASE_URL")
        api_key = api_key or os.getenv("API_KEY") or os.getenv("DATASTREAM_API_KEY")
        tenant_id = tenant_id or os.getenv("TENANT_ID") or os.getenv("DATASTREAM_TENANT_ID")
        return cls(base_url=base_url or "", api_key=api_key or "", tenant_id=tenant_id or "", timeout=timeout)

    def _request(self, method: str, path: str, *, params: Optional[Dict[str, Any]] = None, json: Any = None) -> Dict[str, Any]:
        url = f"{self.base_url}{path if path.startswith('/') else '/' + path}"
        try:
            resp = self._session.request(
                method=method.upper(),
                url=url,
                params=params,
                json=json,
                headers=self._headers,
                timeout=self.timeout,
            )
        except requests.RequestException as e:
            raise DataStreamError(f"Request error: {e}") from e

        content_type = resp.headers.get("Content-Type", "")
        is_json = "application/json" in content_type
        if not resp.ok:
            details = None
            if is_json:
                try:
                    details = resp.json()
                except Exception:
                    details = resp.text
            else:
                details = resp.text
            raise DataStreamError(
                f"HTTP {resp.status_code} error calling {url}",
                status_code=resp.status_code,
                details=details,
            )

        if is_json:
            return resp.json()
        # Fallback
        return {"raw": resp.text}

    def get(self, path: str, *, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        return self._request("GET", path, params=params)

    def iter_pages(self, path: str, *, params: Dict[str, Any]) -> Generator[Dict[str, Any], None, None]:
        """Iterate over paged responses that include pageNumber/pageSize/totalPages/hasNextPage.
        Requires PageSize and PageNumber in params per API.
        """
        current_params = dict(params)
        if "PageNumber" not in current_params:
            current_params["PageNumber"] = 1
        while True:
            page = self.get(path, params=current_params)
            yield page
            # Prefer hasNextPage when available; otherwise use totalPages
            has_next = bool(page.get("hasNextPage"))
            if not has_next:
                total_pages = page.get("totalPages")
                page_number = page.get("pageNumber", current_params["PageNumber"])  # type: ignore[assignment]
                if isinstance(total_pages, int) and isinstance(page_number, int):
                    has_next = page_number < total_pages
            if not has_next:
                break
            current_params["PageNumber"] = int(current_params["PageNumber"]) + 1

    def iter_items(self, path: str, *, params: Dict[str, Any], items_key: str = "items") -> Generator[Dict[str, Any], None, None]:
        for page in self.iter_pages(path, params=params):
            items = page.get(items_key) or []
            for item in items:
                yield item
