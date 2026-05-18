import pandas as pd
import numpy as np

def transform_data(raw_data):
    try:
        df = pd.DataFrame(raw_data)

        df = df[df['Title'] != 'Unknown Product']
        df = df[df['Price'] != 'Price Unavailable']
        df = df[~df['Rating'].astype(str).str.contains('Invalid Rating|Not Rated', case=False, na=False)]
        df.dropna(subset=['Price'], inplace=True)

        df.drop_duplicates(subset=['Title', 'Price', 'Rating', 'Colors', 'Size', 'Gender'], keep='first', inplace=True)

        df['Price'] = df['Price'].astype(str).str.replace('$', '', regex=False).str.replace(',', '', regex=False)
        df['Rating'] = df['Rating'].astype(str).str.replace('⭐', '', regex=False).str.replace(' / 5', '', regex=False).str.strip()
        df['Colors'] = df['Colors'].astype(str).str.replace(' Colors', '', regex=False).str.strip()
        df['Size'] = df['Size'].astype(str).str.replace('Size: ', '', regex=False).str.strip()
        df['Gender'] = df['Gender'].astype(str).str.replace('Gender: ', '', regex=False).str.strip()

        df['Price'] = pd.to_numeric(df['Price'], errors='coerce') * 16000.0
        df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')
        df['Colors'] = pd.to_numeric(df['Colors'], errors='coerce').fillna(0).astype('int64')
        
        df['Title'] = df['Title'].astype('object')
        df['Size'] = df['Size'].astype('object')
        df['Gender'] = df['Gender'].astype('object')
        
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        df.reset_index(drop=True, inplace=True)
        
        print(f"Transformasi sukses! Menghasilkan {len(df)} baris data bersih (Target: 867).")
        return df
        
    except Exception as e:
        print(f"Terjadi kesalahan saat proses transformasi data: {e}")
        return None