import pytest
import pandas as pd
from utils.transform import transform_data

class TestTransform:
    def test_transform_data_success(self):
        raw_dummy_data = [
            {
                "Title": "Baju Valid", "Price": "$10.00", "Rating": "⭐ 4.5 / 5", 
                "Colors": "3 Colors", "Size": "Size: M", "Gender": "Gender: Men", 
                "timestamp": "2026-05-09 10:00:00"
            },
            {
                "Title": "Unknown Product", "Price": "Price Unavailable", "Rating": "Invalid Rating / 5", 
                "Colors": "1 Colors", "Size": "Size: S", "Gender": "Gender: Women", 
                "timestamp": "2026-05-09 10:05:00"
            }
        ]
        
        df = transform_data(raw_dummy_data)

        assert df is not None
        assert len(df) == 1

        assert df.iloc[0]['Price'] == 160000.0

        assert df['Colors'].dtype == 'int32' or df['Colors'].dtype == 'int64'
        assert df.iloc[0]['Colors'] == 3
        
    def test_transform_data_exception(self):
        result = transform_data("Ini Bukan Data Yang Benar")
        assert result is None