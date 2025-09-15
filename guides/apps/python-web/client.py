import requests
from typing import Dict, Any, Optional


class DataStreamClient:
    """Simple client for DataStream FYI APIs"""

    def __init__(self, base_url: str, api_key: str, tenant_id: str):
        self.base_url = base_url.rstrip('/')
        self.headers = {
            'x-api-key': api_key,
            'x-api-tenantid': tenant_id,
            'Accept': 'application/json'
        }

    def get(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """Simple GET request with error propagation"""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        # For localhost development, disable SSL verification
        verify_ssl = not ('localhost' in self.base_url or '127.0.0.1' in self.base_url)
        response = requests.get(url, headers=self.headers, params=params, verify=verify_ssl)
        response.raise_for_status()  # Let errors bubble up
        return response.json()

    def get_companies(self) -> Dict[str, Any]:
        """Get available companies from environments API"""
        params = {'PageSize': 100, 'PageNumber': 1}
        return self.get('/api/environments', params)

    def get_calendar_periods(self) -> Dict[str, Any]:
        """Get available calendar periods"""
        params = {'PageSize': 100, 'PageNumber': 1}
        return self.get('/api/calendar-periods', params)

    def get_reporting_segments(self) -> Dict[str, Any]:
        """Get reporting segments (sites, accounts, entities)"""
        params = {'PageSize': 100, 'PageNumber': 1}
        return self.get('/api/reporting-segments', params)

    def get_balances(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Get balance data with filtering"""
        # Add required pagination parameters
        params['PageSize'] = params.get('PageSize', 100)
        params['PageNumber'] = params.get('PageNumber', 1)

        # Debug: print what we're sending
        print(f"DEBUG: Balance API params: {params}")

        return self.get('/api/balances', params)

    def get_journals(self, account_key: str, year: str = None, period: str = None) -> Dict[str, Any]:
        """Get journal entries for specific account"""
        params = {
            'PageSize': 100,
            'PageNumber': 1
        }

        # Build Expression filter for the API
        filters = [f"fullGlAccount eq '{account_key}'"]

        if year:
            filters.append(f"periodYear eq {year}")
        if period:
            filters.append(f"periodNumber eq {period}")

        params['Expression'] = ' and '.join(filters)

        # Debug: print what we're sending
        print(f"DEBUG: Journal API params: {params}")

        return self.get('/api/journal-details', params)