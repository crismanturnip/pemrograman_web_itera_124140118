# Tugas Praktikum PAW Pertemuan 7

- Nama: Crisman Panorangi Turnip
- NIM: 124140118
- Kelas Praktikum: RB

## Deskripsi dan Relasi Model

Backend REST API berbasis Pyramid, PostgreSQL, SQLAlchemy, Alembic, dan Marshmallow. Model `Category` dan `Product` berelasi satu ke banyak: `products.category_id` adalah foreign key ke `categories.id`, dengan `relationship` pada kedua model. Kedua model menyediakan CRUD melalui service layer. Operasi DELETE memakai soft delete (`is_active = False`) seperti contoh produk pada materi.

Kode aplikasi berada di folder [`products_api`](products_api/).

## Instalasi dan Konfigurasi

Jalankan perintah berikut dari folder `crismanpanorangiturnip_124140118_pertemuan7/products_api` pada PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -e ".[testing]"
Copy-Item .env.example .env
```

Buat database PostgreSQL bernama `products_api_db`. Sesuaikan `DB_USER`, `DB_PASSWORD`, `DB_HOST`, dan `DB_PORT` di `.env` dengan server PostgreSQL yang Anda gunakan. File `.env` berisi kredensial lokal dan tidak diunggah ke GitHub. Pada komputer pengerjaan ini database dan `.env` lokal sudah disiapkan di port `55433`; contoh `.env.example` mengikuti port standar materi `5432`.

Jika instalasi paket pada Windows gagal karena path folder terlalu panjang, petakan folder proyek ke drive pendek lalu jalankan `pip install -e ".[testing]"` dari drive itu. Pada komputer ini digunakan `subst P: "<path lengkap folder products_api>"`.

## Migrasi, Data Awal, Server, dan Tes

File migrasi Alembic untuk dua tabel sudah disertakan. Terapkan migrasi dan isi data contoh yang idempoten:

```powershell
alembic -c development.ini upgrade head
python -m products_api.scripts.initialize_db
pserve development.ini
```

Server tersedia di `http://localhost:6543`. Jalankan tes pada terminal lain:

```powershell
pytest
```

Migrasi awal dibuat dengan `alembic -c development.ini revision --autogenerate -m "Create category and product models"`. Saat memasang proyek dari repositori, cukup jalankan `upgrade head` karena revisinya sudah ada.

## Frontend React (Bonus)

Jalankan server Pyramid terlebih dahulu di `http://localhost:6543`. Buka terminal lain pada folder `crismanpanorangiturnip_124140118_pertemuan7/products-frontend`, lalu jalankan:

```powershell
npm install
npm run dev
```

Buka alamat Vite yang ditampilkan di terminal (biasanya `http://localhost:5173`). Frontend menyediakan daftar, detail, tambah, ubah, dan hapus produk sesuai bagian bonus materi. Form produk mengambil kategori aktif dari endpoint `/api/v1/categories` agar `category_id` yang diwajibkan API dapat dipilih.

### Screenshot Frontend

![Tampilan daftar produk React](products-frontend/screenshots/product-list.png)

## Endpoint

| Method | URL | Fungsi | Status sukses |
| --- | --- | --- | --- |
| GET | `/api/v1/categories` | Daftar kategori aktif | 200 |
| POST | `/api/v1/categories` | Tambah kategori | 201 |
| GET | `/api/v1/categories/{id}` | Detail kategori | 200 |
| PUT | `/api/v1/categories/{id}` | Ubah kategori | 200 |
| DELETE | `/api/v1/categories/{id}` | Soft delete kategori | 204 |
| GET | `/api/v1/products` | Daftar produk aktif | 200 |
| POST | `/api/v1/products` | Tambah produk | 201 |
| GET | `/api/v1/products/{id}` | Detail produk | 200 |
| PUT | `/api/v1/products/{id}` | Ubah produk | 200 |
| DELETE | `/api/v1/products/{id}` | Soft delete produk | 204 |

POST produk memerlukan `name`, `price`, `sku`, dan `category_id` dari kategori aktif. Validasi input dan serialisasi output memakai Marshmallow; input tidak valid atau duplikat menghasilkan 400, sedangkan ID yang tidak ditemukan menghasilkan 404. Tes pytest meliputi model serta endpoint CRUD kategori dan produk.
