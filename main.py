from utils import extract, transform, load

def main():
    print("=== Memulai Pipeline ETL Fashion Studio ===")

    db_url = "postgresql://postgres:12345@localhost:5432/dicoding_etl"
    gsheets_json = "google-sheets-api.json"
    gsheets_url = "https://docs.google.com/spreadsheets/d/1QQDGi5b72O8eSGL-3a8HMVUZVvfTncvCS3DGgUVatiI/edit?usp=sharing"

    # 1. Tahap Extract
    print("\n[1] Fase Ekstraksi (Mengambil data dari 50 halaman...)")
    raw_data = extract.scrape_main(total_pages=50) 
    
    if not raw_data:
        print("Ekstraksi gagal. Pipeline dihentikan.")
        return
        
    print(f"Berhasil mengekstrak {len(raw_data)} baris data mentah.")

    # 2. Tahap Transform
    print("\n[2] Fase Transformasi (Membersihkan data dan konversi tipe...)")
    clean_df = transform.transform_data(raw_data)
    
    if clean_df is None or clean_df.empty:
        print("Transformasi gagal atau DataFrame kosong. Pipeline dihentikan.")
        return
        
    print(f"Berhasil membersihkan data. Tersisa {len(clean_df)} baris data bersih.")

    # 3. Tahap Load
    print("\n[3] Fase Load (Menyimpan data ke CSV, PostgreSQL, dan Google Sheets...)")
    load.load_to_csv(clean_df)
    load.load_to_postgres(clean_df, db_url=db_url, table_name='fashion_products')
    load.load_to_gsheets(clean_df, credential_file=gsheets_json, spreadsheet_url=gsheets_url)

    print("\n=== Seluruh Pipeline ETL Selesai dengan Sukses! ===")

if __name__ == "__main__":
    main()