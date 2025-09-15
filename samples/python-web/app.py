from flask import Flask, render_template, request, flash, redirect, url_for
from client import DataStreamClient
import os
from dotenv import load_dotenv
from typing import Dict, List, Any

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.urandom(24)


def get_client() -> DataStreamClient:
    """Get configured DataStream client"""
    base_url = os.getenv('DATASTREAM_BASE_URL')
    api_key = os.getenv('DATASTREAM_API_KEY')
    tenant_id = os.getenv('DATASTREAM_TENANT_ID')

    # Debug logging
    print(f"DEBUG: Environment variables loaded:")
    print(f"  DATASTREAM_BASE_URL: {base_url}")
    print(f"  DATASTREAM_API_KEY: {api_key}")
    print(f"  DATASTREAM_TENANT_ID: {tenant_id}")

    return DataStreamClient(base_url, api_key, tenant_id)


def extract_unique_segments_from_balances(client) -> Dict[str, List[str]]:
    """Extract unique segment values from balance data for dropdowns"""
    segment2_values = set()
    segment3_values = set()
    segment4_values = set()

    # Get a sample of balances to extract unique segment values
    # We'll get more records to have a good variety
    params = {'PageSize': 500, 'PageNumber': 1}
    try:
        balance_response = client.get_balances(params)
        balances = balance_response.get('items', [])

        print(f"DEBUG: Processing {len(balances)} balance records for segment values")

        for balance in balances:
            if balance.get('segment2'):
                segment2_values.add(balance['segment2'].strip())
            if balance.get('segment3'):
                segment3_values.add(balance['segment3'].strip())
            if balance.get('segment4'):
                segment4_values.add(balance['segment4'].strip())

    except Exception as e:
        print(f"DEBUG: Error getting balance segments: {e}")

    result = {
        'segment2': sorted(list(segment2_values)),
        'segment3': sorted(list(segment3_values)),
        'segment4': sorted(list(segment4_values))
    }

    print(f"DEBUG: Found {len(result['segment2'])} unique segment2 values")
    print(f"DEBUG: Found {len(result['segment3'])} unique segment3 values")
    print(f"DEBUG: Found {len(result['segment4'])} unique segment4 values")

    return result


def prepare_chart_data(balances: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Prepare data for simple bar chart - top 10 accounts by amount"""
    if not balances:
        return {'labels': [], 'datasets': []}

    # Sort by amount and take top 10
    sorted_balances = sorted(balances, key=lambda x: abs(x.get('amountWithSign', 0)), reverse=True)[:10]

    # Use fullGlAccount or glAccount for labels, with lineDescription as fallback
    labels = []
    for balance in sorted_balances:
        account = balance.get('fullGlAccount') or balance.get('glAccount', 'Unknown')
        description = balance.get('lineDescription', '')
        # Show account with description if available, otherwise just account
        if description and description.strip():
            label = f"{account} - {description.strip()[:20]}"
        else:
            label = account
        labels.append(label)

    amounts = [balance.get('amountWithSign', 0) for balance in sorted_balances]

    return {
        'labels': labels,
        'datasets': [{
            'label': 'Account Balances',
            'data': amounts,
            'backgroundColor': 'rgba(54, 162, 235, 0.5)',
            'borderColor': 'rgba(54, 162, 235, 1)',
            'borderWidth': 1
        }]
    }


@app.route('/')
def index():
    """Main page with filters and balance display"""
    try:
        client = get_client()

        # Get filter options from APIs
        companies = client.get_companies()
        periods = client.get_calendar_periods()
        segments = client.get_reporting_segments()

        # Extract unique segment values from actual balance data
        segment_values = extract_unique_segments_from_balances(client)

        return render_template('index.html',
                             companies=companies.get('items', []),
                             periods=periods.get('items', []),
                             segments=segments.get('items', []),
                             segment_values=segment_values)

    except Exception as e:
        flash(f"REST API Error: {str(e)}", "error")
        return render_template('index.html',
                             companies=[],
                             periods=[],
                             segments=[],
                             segment_values={'segment2': [], 'segment3': [], 'segment4': []})


@app.route('/balances', methods=['POST'])
def balances():
    """Load balances based on form submission"""
    try:
        client = get_client()

        # Build query parameters from form
        params = {}

        # Build Expression filter for the API
        filters = []

        if request.form.get('company'):
            # Environment ID from the dropdown (e.g., 'CATO')
            env_id = request.form.get('company')
            filters.append(f"environmentId eq '{env_id}'")
        if request.form.get('year'):
            filters.append(f"periodYear eq {request.form.get('year')}")
        if request.form.get('period'):
            filters.append(f"periodNumber eq {request.form.get('period')}")
        if request.form.get('gl_prefix'):
            filters.append(f"startswith(fullGlAccount, '{request.form.get('gl_prefix')}')")
        if request.form.get('segment2'):
            filters.append(f"segment2 eq '{request.form.get('segment2')}'")
        if request.form.get('segment3'):
            filters.append(f"segment3 eq '{request.form.get('segment3')}'")
        if request.form.get('min_amount'):
            filters.append(f"amountWithSign ge {request.form.get('min_amount')}")
        if request.form.get('max_amount'):
            filters.append(f"amountWithSign le {request.form.get('max_amount')}")

        if filters:
            params['Expression'] = ' and '.join(filters)

        # Add paging parameters
        page_size = int(request.form.get('page_size', '20'))
        page_number = int(request.form.get('page_number', '1'))
        params['PageSize'] = page_size
        params['PageNumber'] = page_number

        # Add sorting
        if request.form.get('sort_by'):
            sort_field = request.form.get('sort_by')
            sort_direction = request.form.get('sort_direction', 'asc')
            params['OrderBy'] = f"{sort_field} {sort_direction}"

        # Get balances from API
        balance_response = client.get_balances(params)
        balances_data = balance_response.get('items', [])
        total_count = balance_response.get('totalCount', 0)
        total_pages = (total_count + page_size - 1) // page_size if total_count > 0 else 1

        # Get filter options again for the form
        companies = client.get_companies()
        periods = client.get_calendar_periods()
        segments = client.get_reporting_segments()

        # Extract unique segment values from actual balance data
        segment_values = extract_unique_segments_from_balances(client)

        # Prepare chart data
        chart_data = prepare_chart_data(balances_data)

        return render_template('index.html',
                             companies=companies.get('items', []),
                             periods=periods.get('items', []),
                             segments=segments.get('items', []),
                             segment_values=segment_values,
                             balances=balances_data,
                             chart_data=chart_data,
                             total_count=total_count,
                             page_size=page_size,
                             page_number=page_number,
                             total_pages=total_pages,
                             selected_company=request.form.get('company'),
                             selected_year=request.form.get('year'),
                             selected_period=request.form.get('period'),
                             selected_gl_prefix=request.form.get('gl_prefix'),
                             selected_segment2=request.form.get('segment2'),
                             selected_segment3=request.form.get('segment3'),
                             selected_min_amount=request.form.get('min_amount'),
                             selected_max_amount=request.form.get('max_amount'),
                             selected_sort_by=request.form.get('sort_by'),
                             selected_sort_direction=request.form.get('sort_direction'),
                             filter_params=request.form.to_dict())

    except Exception as e:
        flash(f"Failed to load balances: {str(e)}", "error")
        return redirect(url_for('index'))


@app.route('/journals/<account_key>')
def journals(account_key):
    """Show journal entries for specific account"""
    try:
        client = get_client()

        # Get year and period from query parameters
        year = request.args.get('year')
        period = request.args.get('period')

        # Get journal entries for the account with filtering
        journal_response = client.get_journals(account_key, year, period)
        journals_data = journal_response.get('items', [])

        return render_template('journals.html',
                             journals=journals_data,
                             account_key=account_key,
                             year=year,
                             period=period)

    except Exception as e:
        flash(f"Failed to load journals: {str(e)}", "error")
        return redirect(url_for('index'))


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    flash("Page not found", "error")
    return redirect(url_for('index'))


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    flash("Internal server error occurred", "error")
    return redirect(url_for('index'))


if __name__ == '__main__':
    # Check required environment variables
    required_vars = ['DATASTREAM_BASE_URL', 'DATASTREAM_API_KEY', 'DATASTREAM_TENANT_ID']
    missing_vars = [var for var in required_vars if not os.getenv(var)]

    if missing_vars:
        print(f"Missing required environment variables: {', '.join(missing_vars)}")
        print("Please set these in your .env file or environment")
        exit(1)

    app.run(debug=True, host='0.0.0.0', port=5000)