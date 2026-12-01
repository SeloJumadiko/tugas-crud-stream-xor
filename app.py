import base64
import hashlib
import random
import mysql.connector

# Kunci rahasia untuk proses enkripsi dan dekripsi Stream XOR
KUNCI_RAHASIA = "kunci_rahasia_2026"


def proses_stream_xor(data_bytes, kunci):
  """Inti algoritma Stream XOR: menghasilkan aliran byte acak (keystream)

  dari kunci, lalu melakukan operasi XOR (^) dengan setiap byte data.
  """
  seed = int.from_bytes(hashlib.sha256(kunci.encode("utf-8")).digest(), "big")
  rng = random.Random(seed)

  hasil = bytearray()
  for byte in data_bytes:
    keystream_byte = rng.randint(0, 255)
    hasil.append(byte ^ keystream_byte)
  return bytes(hasil)


def enkripsi(teks_asli, kunci):
  data_bytes = teks_asli.encode("utf-8")
  terenkripsi_bytes = proses_stream_xor(data_bytes, kunci)
  # Ubah ke Base64 agar karakter acak aman disimpan di tabel MySQL
  return base64.b64encode(terenkripsi_bytes).decode("utf-8")


def dekripsi(teks_base64, kunci):
  terenkripsi_bytes = base64.b64decode(teks_base64.encode("utf-8"))
  asli_bytes = proses_stream_xor(terenkripsi_bytes, kunci)
  return asli_bytes.decode("utf-8")


def koneksi_db():
  return mysql.connector.connect(
      host="localhost", user="root", password="", database="db_kripto_crud"
  )


# 1. CREATE (Tambah Data)
def create_data():
  judul = input("Masukkan Judul Catatan : ")
  isi = input("Masukkan Isi Rahasia   : ")
  isi_enkripsi = enkripsi(isi, KUNCI_RAHASIA)

  db = koneksi_db()
  cursor = db.cursor()
  sql = "INSERT INTO catatan_rahasia (judul, isi_rahasia) VALUES (%s, %s)"
  cursor.execute(sql, (judul, isi_enkripsi))
  db.commit()
  print(f"\n[BERHASIL] Data disimpan! Ciphertext di MySQL: {isi_enkripsi}")
  cursor.close()
  db.close()


# 2. READ (Lihat Data)
def read_data():
  db = koneksi_db()
  cursor = db.cursor()
  cursor.execute("SELECT id, judul, isi_rahasia FROM catatan_rahasia")
  semua_data = cursor.fetchall()

  print("\n=== DAFTAR CATATAN RAHASIA ===")
  if not semua_data:
    print("(Data masih kosong)")
  for row in semua_data:
    id_data, judul, isi_enkripsi = row
    isi_asli = dekripsi(isi_enkripsi, KUNCI_RAHASIA)
    print(f"ID                 : {id_data}")
    print(f"Judul              : {judul}")
    print(f"Isi di DB (Cipher) : {isi_enkripsi}")
    print(f"Isi Asli (Plain)   : {isi_asli}")
    print("-" * 35)
  cursor.close()
  db.close()


# 3. UPDATE (Ubah Data)
def update_data():
  read_data()
  id_data = input("Masukkan ID data yang akan diubah : ")
  judul_baru = input("Masukkan Judul Baru               : ")
  isi_baru = input("Masukkan Isi Rahasia Baru         : ")
  isi_enkripsi = enkripsi(isi_baru, KUNCI_RAHASIA)

  db = koneksi_db()
  cursor = db.cursor()
  sql = (
      "UPDATE catatan_rahasia SET judul = %s, isi_rahasia = %s WHERE id = %s"
  )
  cursor.execute(sql, (judul_baru, isi_enkripsi, id_data))
  db.commit()
  print("\n[BERHASIL] Data diperbarui!")
  cursor.close()
  db.close()


# 4. DELETE (Hapus Data)
def delete_data():
  read_data()
  id_data = input("Masukkan ID data yang akan dihapus: ")

  db = koneksi_db()
  cursor = db.cursor()
  sql = "DELETE FROM catatan_rahasia WHERE id = %s"
  cursor.execute(sql, (id_data,))
  db.commit()
  print("\n[BERHASIL] Data dihapus!")
  cursor.close()
  db.close()


def menu_utama():
  while True:
    print("\n==========================================")
    print("  SIMULASI CRUD MYSQL + KRIPTOGRAFI XOR")
    print("==========================================")
    print("1. Tambah Data (Create)")
    print("2. Lihat Data (Read)")
    print("3. Ubah Data (Update)")
    print("4. Hapus Data (Delete)")
    print("5. Keluar")
    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
      create_data()
    elif pilihan == "2":
      read_data()
    elif pilihan == "3":
      update_data()
    elif pilihan == "4":
      delete_data()
    elif pilihan == "5":
      print("Program selesai.")
      break
    else:
      print("Pilihan tidak valid, silakan masukkan angka 1 sampai 5.")


if __name__ == "__main__":
  menu_utama()