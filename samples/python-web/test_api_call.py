#!/usr/bin/env python
"""Test script to simulate form submission and see exact API call"""

import requests
from urllib.parse import urlencode

# Simulate the form submission
form_data = {
    'company': 'CATO',
    'year': '2024',
    'period': '1',
    'gl_prefix': 'C01'
}

print("Testing Python Web App Form Submission")
print("=" * 60)
print("\nForm Data Submitted:")
for key, value in form_data.items():
    print(f"  {key}: {value}")

# Submit to the Flask app
flask_url = "http://localhost:5000/balances"
print(f"\nSubmitting POST to: {flask_url}")

try:
    response = requests.post(flask_url, data=form_data)
    print(f"Response Status: {response.status_code}")

    # The Flask app should show debug output with the API params
    print("\n*** CHECK THE FLASK CONSOLE OUTPUT FOR: ***")
    print("DEBUG: Balance API params: {...}")
    print("\nThis will show the exact parameters being sent to the API")

except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 60)
print("\nNow let's test the API directly with the expected Expression:")
print("=" * 60)

# Build the Expression filter as the app would
filters = []
if form_data.get('company') == 'CATO':
    filters.append("companyCode eq 'C'")
if form_data.get('year'):
    filters.append(f"periodYear eq {form_data['year']}")
if form_data.get('period'):
    filters.append(f"periodNumber eq {form_data['period']}")
if form_data.get('gl_prefix'):
    filters.append(f"startswith(fullGlAccount, '{form_data['gl_prefix']}')")

expression = ' and '.join(filters)

api_params = {
    'Expression': expression,
    'PageSize': 100,
    'PageNumber': 1
}

print(f"\nExpected API Parameters:")
print(f"  Expression: {api_params['Expression']}")
print(f"  PageSize: {api_params['PageSize']}")
print(f"  PageNumber: {api_params['PageNumber']}")

# Test directly against the API
api_url = "https://localhost:7092/api/balances"
headers = {
    'x-api-key': 'dev-api-key-12345678',
    'x-api-tenantid': 'development-tenant',
    'Accept': 'application/json'
}

print(f"\nTesting API directly: {api_url}")
print(f"Query String: ?{urlencode(api_params)}")

import urllib3
urllib3.disable_warnings()

try:
    api_response = requests.get(api_url, headers=headers, params=api_params, verify=False)
    print(f"\nAPI Response Status: {api_response.status_code}")

    if api_response.status_code == 200:
        data = api_response.json()
        items = data.get('items', [])
        print(f"Items Returned: {len(items)}")
        print(f"Total Count: {data.get('totalCount', 0)}")

        if items:
            print("\nFirst item from API:")
            item = items[0]
            print(f"  Year: {item.get('periodYear')}")
            print(f"  Period: {item.get('periodNumber')}")
            print(f"  Company: {item.get('companyCode')}")
            print(f"  GL Account: {item.get('fullGlAccount')}")
            print(f"  Description: {item.get('lineDescription')}")
        else:
            print("\nNo items returned from API")
    else:
        print(f"API Error: {api_response.text[:200]}")

except Exception as e:
    print(f"API Error: {e}")

print("\n" + "=" * 60)
print("COMPLETE QUERY STRING TO TEST IN API:")
print(f"{api_url}?{urlencode(api_params)}")
print("=" * 60)