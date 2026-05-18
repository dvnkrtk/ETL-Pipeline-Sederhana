# ETL Pipeline Fashion Studio

Pipeline ETL sederhana untuk mengambil data produk dari website **Fashion Studio**, melakukan proses pembersihan dan transformasi data, lalu menyimpannya ke dalam file CSV dan Google Sheets.

## Deskripsi Proyek

Pipeline yang dibangun bertujuan untuk membantu perusahaan retail fashion dalam melakukan analisis kompetitor dengan mengambil data produk dari website Fashion Studio.

Proses ETL meliputi:

- **Extract** → Mengambil data produk dari website Fashion Studio.
- **Transform** → Membersihkan dan memproses data agar siap digunakan.
- **Load** → Menyimpan data ke file CSV dan Google Sheets.

Website sumber data:  
https://fashion-studio.dicoding.dev

---

## Teknologi yang Digunakan

- Python
- Pandas
- Requests
- BeautifulSoup4
- Pytest
- Google Sheets API

---

## Struktur Proyek

```bash
submission-pemda/
│
├── tests/
│   ├── test_extract.py
│   ├── test_transform.py
│   └── test_load.py
│
├── utils/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
│
├── main.py
├── products.csv
├── requirements.txt
├── submission.txt
├── google-sheets-api.json
└── README.md
```

---

## Alur ETL Pipeline

### 1. Extract
Mengambil data produk dari website menggunakan web scraping.

Data yang diambil meliputi:
- Nama produk
- Harga
- Rating
- Warna
- Ukuran
- Gender

### 2. Transform
Melakukan proses:
- Menghapus data kosong/null
- Membersihkan format harga
- Mengubah tipe data
- Menghapus duplikasi data
- Menyesuaikan format dataset

### 3. Load
Data yang telah diproses akan:
- Disimpan ke file `products.csv`
- Dikirim ke Google Sheets

---

## Cara Menjalankan Proyek

### 1. Clone Repository

```bash
git clone https://github.com/dvnkrtk/ETL-Pipeline-Sederhana.git
cd nama-repository
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Jalankan ETL Pipeline

```bash
python main.py
```

---

## Menjalankan Testing

### Menjalankan Unit Test

```bash
python -m pytest tests
```

### Menjalankan Test Coverage

```bash
coverage run -m pytest tests
coverage report
```

---

## 🔐 Konfigurasi Google Sheets API

Tambahkan file credential Google Sheets API:

```bash
google-sheets-api.json
```

Pastikan credential tersebut sudah terhubung dengan Google Cloud Project dan Google Sheets API telah aktif.

---

## Contoh Dataset

| Title | Price | Rating | Colors | Size | Gender |
|------|------|------|------|------|------|
| Basic T-Shirt | 120000 | 4.5 | Black | M | Men |

---

## Author

**Devina Kartika**  
Teknik Informatika — Institut Teknologi Sumatera (ITERA)

---

## Lisensi
Proyek ini dibuat untuk kebutuhan pembelajaran dan submission kelas Dicoding.
