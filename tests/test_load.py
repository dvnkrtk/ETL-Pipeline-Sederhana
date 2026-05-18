import pytest
import pandas as pd
from unittest.mock import patch, MagicMock
from utils.load import load_to_csv, load_to_postgres, load_to_gsheets

class TestLoad:
    @pytest.fixture
    def dummy_df(self):
        return pd.DataFrame({
            'Title': ['T-Shirt'],
            'Price': [160000.0],
            'timestamp': [pd.Timestamp('2026-05-09 10:00:00')]
        })

    @patch('pandas.DataFrame.to_csv')
    def test_load_to_csv_success(self, mock_to_csv, dummy_df):
        result = load_to_csv(dummy_df, 'dummy.csv')
        assert result is True

    @patch('pandas.DataFrame.to_csv')
    def test_load_to_csv_exception(self, mock_to_csv, dummy_df):
        mock_to_csv.side_effect = Exception("Mock Error CSV")
        result = load_to_csv(dummy_df, 'dummy.csv')
        assert result is False

    @patch('utils.load.create_engine')
    @patch('pandas.DataFrame.to_sql')
    def test_load_to_postgres_success(self, mock_to_sql, mock_create_engine, dummy_df):
        result = load_to_postgres(dummy_df, 'sqlite:///:memory:', 'dummy_table')
        assert result is True

    @patch('utils.load.create_engine')
    def test_load_to_postgres_exception(self, mock_create_engine, dummy_df):
        mock_create_engine.side_effect = Exception("Mock Error Database")
        result = load_to_postgres(dummy_df, 'sqlite:///:memory:', 'dummy_table')
        assert result is False

    @patch('utils.load.gspread.service_account')
    def test_load_to_gsheets_success(self, mock_gspread, dummy_df):
        mock_sh = MagicMock()
        mock_worksheet = MagicMock()
        mock_sh.get_worksheet.return_value = mock_worksheet
        mock_gc = MagicMock()
        mock_gc.open_by_url.return_value = mock_sh
        mock_gspread.return_value = mock_gc

        result = load_to_gsheets(dummy_df, 'dummy.json', 'http://dummy.url')
        assert result is True

    @patch('utils.load.gspread.service_account')
    def test_load_to_gsheets_exception(self, mock_gspread, dummy_df):
        mock_gspread.side_effect = Exception("Mock Error GSheets")
        result = load_to_gsheets(dummy_df, 'dummy.json', 'http://dummy.url')
        assert result is False