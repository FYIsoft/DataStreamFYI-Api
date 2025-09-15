"""Simple tests for the Python web app"""
import unittest
from unittest.mock import Mock, patch
import os
import sys

# Add the current directory to Python path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from client import DataStreamClient
from app import app, prepare_chart_data


class TestDataStreamClient(unittest.TestCase):
    """Test the DataStream client"""

    def setUp(self):
        self.client = DataStreamClient(
            "https://api.example.com",
            "test-key",
            "test-tenant"
        )

    def test_client_initialization(self):
        """Test client initializes correctly"""
        self.assertEqual(self.client.base_url, "https://api.example.com")
        self.assertEqual(self.client.headers['x-api-key'], "test-key")
        self.assertEqual(self.client.headers['x-api-tenantid'], "test-tenant")

    @patch('requests.get')
    def test_get_method(self, mock_get):
        """Test GET method works correctly"""
        mock_response = Mock()
        mock_response.json.return_value = {"data": "test"}
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = self.client.get('/api/test')

        self.assertEqual(result, {"data": "test"})
        mock_get.assert_called_once()


class TestAppFunctions(unittest.TestCase):
    """Test app utility functions"""

    def test_prepare_chart_data_empty(self):
        """Test chart data preparation with empty input"""
        result = prepare_chart_data([])
        self.assertEqual(result['labels'], [])
        self.assertEqual(result['datasets'], [])

    def test_prepare_chart_data_with_balances(self):
        """Test chart data preparation with balance data"""
        balances = [
            {'accountKey': 'A001', 'amount': 1000},
            {'accountKey': 'A002', 'amount': 500},
            {'accountKey': 'A003', 'amount': 1500}
        ]

        result = prepare_chart_data(balances)

        # Should be sorted by amount (highest first)
        self.assertEqual(result['labels'], ['A003', 'A001', 'A002'])
        self.assertEqual(result['datasets'][0]['data'], [1500, 1000, 500])


class TestFlaskApp(unittest.TestCase):
    """Test Flask application"""

    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_index_route_exists(self):
        """Test that index route responds"""
        with patch.dict(os.environ, {
            'DATASTREAM_BASE_URL': 'https://api.example.com',
            'DATASTREAM_API_KEY': 'test-key',
            'DATASTREAM_TENANT_ID': 'test-tenant'
        }):
            with patch('app.DataStreamClient') as mock_client:
                mock_instance = Mock()
                mock_instance.get_companies.side_effect = Exception("API Error")
                mock_client.return_value = mock_instance

                response = self.app.get('/')
                self.assertEqual(response.status_code, 200)


if __name__ == '__main__':
    unittest.main()