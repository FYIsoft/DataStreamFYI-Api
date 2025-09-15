import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
from seleniumwire import webdriver as wire_webdriver

def test_ui_and_capture_api_calls():
    """Test the UI and capture exact API calls"""

    # Setup Chrome options
    chrome_options = Options()
    chrome_options.add_argument('--ignore-certificate-errors')
    chrome_options.add_argument('--allow-insecure-localhost')

    # Use selenium-wire to capture network traffic
    driver = wire_webdriver.Chrome(options=chrome_options)

    try:
        # Navigate to the app
        print("Opening application at http://localhost:5000")
        driver.get("http://localhost:5000")
        time.sleep(2)

        # Fill in the form
        print("\nFilling form:")

        # Select Company (CATO)
        company_select = Select(driver.find_element(By.ID, "company"))
        company_select.select_by_value("CATO")
        print("  Company: CATO")

        # Select Year (2024)
        year_select = Select(driver.find_element(By.ID, "year"))
        year_select.select_by_value("2024")
        print("  Year: 2024")

        # Select Period (1)
        period_select = Select(driver.find_element(By.ID, "period"))
        period_select.select_by_value("1")
        print("  Period: 1")

        # Enter GL Prefix
        gl_prefix = driver.find_element(By.ID, "gl_prefix")
        gl_prefix.send_keys("C01")
        print("  GL Prefix: C01")

        # Clear previous requests
        del driver.requests[:]

        # Click Load Balances button
        print("\nClicking 'Load Balances' button...")
        submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        submit_button.click()

        # Wait for the request to complete
        time.sleep(3)

        # Capture API requests
        print("\n=== CAPTURED API REQUESTS ===")
        for request in driver.requests:
            if '/api/balances' in request.url:
                print(f"\nAPI URL: {request.url}")
                print(f"Method: {request.method}")

                # Parse URL to get query parameters
                from urllib.parse import urlparse, parse_qs
                parsed = urlparse(request.url)
                params = parse_qs(parsed.query)

                print("\nQuery Parameters:")
                for key, value in params.items():
                    print(f"  {key}: {value[0] if value else ''}")

                print("\nHeaders:")
                for header, value in request.headers.items():
                    if header.lower() in ['x-api-key', 'x-api-tenantid', 'accept']:
                        print(f"  {header}: {value}")

                # Get response
                if request.response:
                    print(f"\nResponse Status: {request.response.status_code}")
                    if request.response.status_code == 200:
                        try:
                            body = json.loads(request.response.body.decode('utf-8'))
                            print(f"Response Items Count: {len(body.get('items', []))}")
                            print(f"Total Count: {body.get('totalCount', 0)}")

                            # Show first item if exists
                            if body.get('items'):
                                first_item = body['items'][0]
                                print("\nFirst Item in Response:")
                                print(f"  Year: {first_item.get('periodYear')}")
                                print(f"  Period: {first_item.get('periodNumber')}")
                                print(f"  Company: {first_item.get('companyCode')}")
                                print(f"  Description: {first_item.get('lineDescription')}")
                        except:
                            pass

                print("\n" + "="*50)

        # Check if any results are displayed
        try:
            results_table = driver.find_element(By.CSS_SELECTOR, ".results-section table")
            rows = results_table.find_elements(By.CSS_SELECTOR, "tbody tr")
            print(f"\nUI Display: Found {len(rows)} rows in results table")

            if rows:
                first_row = rows[0]
                cells = first_row.find_elements(By.TAG_NAME, "td")
                print("\nFirst row displayed in UI:")
                print(f"  Environment: {cells[0].text}")
                print(f"  Book Code: {cells[1].text}")
                print(f"  Period: {cells[2].text}")
                print(f"  GL Account: {cells[3].text}")
                print(f"  Description: {cells[4].text}")
                print(f"  Amount: {cells[5].text}")
        except NoSuchElementException:
            print("\nNo results table found in UI")

    finally:
        input("\nPress Enter to close browser...")
        driver.quit()

if __name__ == "__main__":
    test_ui_and_capture_api_calls()