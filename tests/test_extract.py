import pytest
from unittest.mock import patch, Mock
from utils.extract import scrape_main

class TestExtract:
    @patch('utils.extract.requests.get')
    def test_scrape_main_success(self, mock_get):

        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.text = """
        <html>
            <div class="collection-card">
                <h3 class="product-title">T-Shirt Mock</h3>
                <span class="price">$25.00</span>
                <p style="font-size: 14px; color: #777;">Rating: 4.5 / 5</p>
                <p style="font-size: 14px; color: #777;">3 Colors</p>
                <p style="font-size: 14px; color: #777;">Size: L</p>
                <p style="font-size: 14px; color: #777;">Gender: Unisex</p>
            </div>
        </html>
        """
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = scrape_main(start_page=1, total_pages=1)

        assert result is not None
        assert len(result) == 1
        assert result[0]['Title'] == 'T-Shirt Mock'
        assert result[0]['Price'] == '$25.00'
        assert 'timestamp' in result[0]

    @patch('utils.extract.requests.get')
    def test_scrape_main_exception(self, mock_get):
        mock_get.side_effect = Exception("Mocked Connection Error")
        
        result = scrape_main(total_pages=1)

        assert result is None