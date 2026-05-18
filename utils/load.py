import pandas as pd
from sqlalchemy import create_engine
import gspread

def load_to_csv(df, filename='products.csv'):

    try:
        df.to_csv(filename, index=False)
        print(f"[CSV] Data berhasil disimpan ke {filename}")
        return True
    except Exception as e:
        print(f"[CSV] Gagal menyimpan data: {e}")
        return False

def load_to_postgres(df, db_url, table_name='fashion_products'):
    try:
        engine = create_engine(db_url)
        df.to_sql(table_name, con=engine, if_exists='replace', index=False)
        print(f"[PostgreSQL] Data berhasil disimpan ke tabel '{table_name}'")
        return True
    except Exception as e:
        print(f"[PostgreSQL] Gagal menyimpan data: {e}")
        return False

def load_to_gsheets(df, credential_file, spreadsheet_url):
    try:
        gc = gspread.service_account(filename=credential_file)

        sh = gc.open_by_url(spreadsheet_url)
        worksheet = sh.get_worksheet(0)

        df_gs = df.copy()
        df_gs['timestamp'] = df_gs['timestamp'].astype(str) 
        df_gs.fillna('', inplace=True) 

        worksheet.clear()

        data_to_upload = [df_gs.columns.values.tolist()] + df_gs.values.tolist()
        worksheet.update(data_to_upload)
        
        print("[Google Sheets] Data berhasil diperbarui di spreadsheet.")
        return True
    except Exception as e:
        print(f"[Google Sheets] Gagal menyimpan data: {e}")
        return False