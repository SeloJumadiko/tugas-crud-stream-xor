# Simulasi CRUD MySQL dengan Kriptografi Simetris Stream XOR

Aplikasi berbasis Python untuk menyimulasikan operasi **Create, Read, Update, dan Delete (CRUD)** pada database MySQL dengan mengamankan data sensitif menggunakan algoritma kriptografi simetris **Stream XOR**.

## Cara Kerja Stream XOR pada Aplikasi Ini
1. **Kriptografi Simetris:** Proses enkripsi dan dekripsi menggunakan satu kunci rahasia yang sama (`KUNCI_RAHASIA`).
2. **Pembentukan Keystream:** Kunci rahasia di-hash menggunakan SHA-256 sebagai *seed* generator angka acak deterministik (`random.Random`) sehingga menghasilkan aliran byte acak (*keystream*) yang panjangnya mengikuti panjang data.
3. **Operasi Bitwise XOR (`^`):**
   - **Enkripsi:** `Plaintext (byte) ^ Keystream (byte) = Ciphertext`
   - **Dekripsi:** `Ciphertext (byte) ^ Keystream (byte) = Plaintext`
4. **Encoding Base64:** Hasil byte terenkripsi dikonversi ke format Base64 agar aman disimpan pada tipe data `TEXT` di MySQL tanpa merusak karakter.

## Penjelasan Struktur Kode (`app.py`)
- `proses_stream_xor(data_bytes, kunci)`: Fungsi inti untuk membangkitkan *keystream* dan melakukan operasi XOR per byte.
- `enkripsi()` & `dekripsi()`: Fungsi pembungkus untuk konversi teks UTF-8 dan Base64 sebelum/sesudah proses XOR.
- `koneksi_db()`: Mengatur koneksi dari Python ke server MySQL lokal.
- `create_data()`: Menerima input pengguna, mengenkripsi isi catatan, dan menyimpannya ke tabel `catatan_rahasia`.
- `read_data()`: Mengambil data dari MySQL, menampilkan bentuk *ciphertext* asli di database, serta hasil dekripsinya.
- `update_data()`: Memperbarui data berdasarkan `id` dengan mengenkripsi ulang isi catatan yang baru.
- `delete_data()`: Menghapus baris data berdasarkan `id`.

## Panduan Menjalankan Aplikasi
1. Pastikan **MySQL** (misalnya melalui XAMPP) sudah berjalan.
2. Buat database baru bernama `db_kripto_crud` di phpMyAdmin, lalu **Import** file `db_kripto_crud.sql`.
3. Instal library connector MySQL:
	bash
	pip install mysql-connector-python
4. Sesuaikan konfigurasi `user` dan `password` pada fungsi `koneksi_db()` di dalam `app.py` jika MySQL menggunakan password.
5. Jalankan program melalui terminal:
	bash
	python app.py