# Sistem Perpustakaan Mini (Tahap 1: Array & Struct)

Project Semester - Algoritma dan Struktur Data Sistem Informasi, FTI Unmer Malang | Semester 3 | Tahun Ajaran 2026/2027
Dosen Pengampu: Amadea Permana Sanusi, S.Tr.T., M.Tr.Kom

## 1. Nama & Anggota Kelompok

**Nama sistem:** Sistem Perpustakaan Mini (PerpusMini)
**Tema:** Tema 3 - Perpustakaan Mini
**Kelompok:** Kelompok 2

| No | Nama Lengkap | NIM | Username GitHub |
|----|--------------|-----|-----------------|
| 1 | Putra Umbu Tonga Wohangara | 25083000084 | putraumbu84 |
| 2 | Viggrius Dangkur | 25083000095 | vikidangkur-svg |
| 3 | Agustian Vianney Calado Jandu | 25083000018 | vigojandu73 |
| 4 | Marselus Salvano Tikung | 25083000042 | cellosalvano2007 |
| 5 | Justin Putra Oktavian Lou | 25083000082 | JustinPutra24 |

## 2. Deskripsi Sistem

Sistem Perpustakaan Mini adalah program Python berbasis terminal (CLI) yang membantu petugas perpustakaan mengelola koleksi buku. Petugas dapat mencatat buku baru, melihat seluruh koleksi, mencari buku, memperbarui status peminjaman, memfilter buku berdasarkan genre, dan menghapus buku dari koleksi. Seluruh data disimpan dalam list of dict (Array of Struct) di memori, sehingga data hilang saat program ditutup (sesuai ketentuan Tahap 1).

## 3. Cara Menjalankan

Prasyarat: Python 3.8 atau lebih baru. Tidak memerlukan library eksternal.

```bash
# 1. Clone repository
git clone https://github.com/putraumbu84/asd-project-perpustakaan-kelompok2.git

# 2. Masuk ke folder project
cd asd-project-perpustakaan-kelompok2

# 3. Jalankan program
python main.py
```

Pengujian otomatis (opsional): `python uji_fitur.py`. Pengujian mencakup F1 sampai F6, pembatalan di F1, validasi tahun terbit, dan pencarian kode yang membedakan huruf besar/kecil. Jika semua lolos, muncul tulisan "SEMUA PENGUJIAN LULUS".

Tips: ketik `batal` pada isian apa pun di Fitur 1 (Tambah Buku) untuk membatalkan proses dan kembali ke menu. Di fitur lain, kata `batal` diperlakukan sebagai teks biasa.

## 4. Fitur yang Sudah Ada

| Kode | Fitur | Keterangan |
|------|-------|------------|
| F1 | Tambah Buku Baru | Validasi: semua isian wajib diisi, kode buku tidak boleh duplikat (huruf besar/kecil tidak dibedakan, jadi `bk001` dan `BK001` dianggap sama), tahun terbit angka bulat positif dan tidak melebihi tahun sekarang. Status otomatis "Tersedia". |
| F2 | Tampilkan Semua Buku | Tabel lengkap dengan penanda [TERSEDIA]/[DIPINJAM] dan ringkasan total, Tersedia, Dipinjam. |
| F3 | Cari Buku | Berdasarkan kode (exact match, huruf besar/kecil dibedakan) atau judul (partial match, tidak case sensitive). |
| F4 | Update Status Buku | Toggle otomatis Tersedia <-> Dipinjam dengan konfirmasi (y/n). Kode buku dicari dengan exact match. |
| F5 | Filter Buku by Genre | Partial match dan tidak case sensitive. |
| F6 | Hapus Buku | Buku berstatus Dipinjam ditolak; konfirmasi (y/n) sebelum dihapus. Kode buku dicari dengan exact match. |

Struktur folder:

```
asd-project-perpustakaan-kelompok2/
|-- main.py          # Entry point: menu utama dan loop program
|-- buku.py          # Data buku (Array of Struct) dan fungsi F1-F6
|-- riwayat.py       # Tahap 2: Doubly Linked List (R1-R4)
|-- undo.py          # Tahap 3: Stack (U1-U5)
|-- antrean.py       # Tahap 4: Queue (Q1-Q6)
|-- uji_fitur.py     # Pengujian otomatis Tahap 1 sampai 4
`-- README.md        # Dokumentasi
```

## 5. Pembagian Tugas

| Anggota | Bagian yang Dikerjakan | File / Fungsi |
|---------|------------------------|---------------|
| Putra Umbu Tonga Wohangara | Setup repository, menu utama, README | main.py: tampilkan_menu(), jalankan_program(); README.md |
| Viggrius Dangkur | F1 Tambah Buku beserta seluruh validasinya | buku.py: tambah_buku(), minta_kode_baru(), minta_teks(), minta_tahun(), validasi_tahun(), minta_input_wajib(), buat_buku() |
| Agustian Vianney Calado Jandu | F2 Tampilkan Semua Buku dan F5 Filter Genre | buku.py: tampilkan_semua_buku(), cetak_tabel(), hitung_ringkasan(), potong_teks(), filter_buku_by_genre() |
| Marselus Salvano Tikung | F3 Cari Buku dan F4 Update Status | buku.py: cari_buku(), cari_berdasarkan_kode(), cari_berdasarkan_judul(), cari_indeks_by_kode(), kode_sudah_ada(), update_status_buku(), cetak_detail() |
| Justin Putra Oktavian Lou | F6 Hapus Buku dan pengujian otomatis | buku.py: hapus_buku(), minta_konfirmasi(); uji_fitur.py |

| Viggrius Dangkur | Tahap 2-4: commit modul riwayat, undo, dan antrean beserta integrasi ke menu | riwayat.py, undo.py, antrean.py, main.py, buku.py (commit 49cb04b) |
| Justin Putra Oktavian Lou | Tahap 2: pengujian tambahan riwayat | uji_riwayat_tambahan.py (commit 851a88d) |
| Agustian Vianney Calado Jandu | Tahap 3: dokumentasi Undo (Stack) | README.md, bagian Tahap 3 (commit fff156d) |
| Marselus Salvano Tikung | Tahap 4: dokumentasi antrean (Queue) | README.md, bagian Tahap 4 (isi setelah commit Marselus tercatat atas namanya) |
| Putra Umbu Tonga Wohangara | Tahap 2-4: pembaruan pembagian tugas dan dokumentasi | README.md |

## Tahap 2 sampai 4

| Tahap | Struktur Data | File | Fitur |
|-------|---------------|------|-------|
| 2 | Doubly Linked List (head dan tail) | riwayat.py | R1 catat riwayat otomatis, R2 tampilkan seluruh riwayat, R3 riwayat per buku, R4 riwayat terbaru |
| 3 | Stack | undo.py | U1 rekam aksi, U2 pembalikan per jenis aksi, U3 undo satu aksi, U4 catat UNDO di riwayat, U5 lihat aksi terakhir |
| 4 | Queue (collections.deque) | antrean.py | Q1 masuk antrean, Q2 layani antrean, Q3 lihat antrean, Q4 lihat terdepan, Q5 hitung antrean, Q6 catat riwayat dan reset Undo |

Menu 7 sampai 14 pada main.py memanggil fitur tahap 2 sampai 4. Aksi layani antrean
mengosongkan stack Undo karena aksi tersebut tidak dapat dibalik.

Pengujian: `python uji_fitur.py` (harus menampilkan "SEMUA PENGUJIAN LULUS").

## Tahap 3 - Undo Aksi dengan Stack

Fitur Undo memakai struktur data **Stack** (LIFO: Last In, First Out), sehingga aksi yang dibatalkan selalu aksi yang paling terakhir dilakukan. Stack ini terpisah dari riwayat. Riwayat adalah catatan permanen, sedangkan stack hanya daftar kerja sementara untuk membatalkan aksi.

**File:** `undo.py` (class `Stack` dengan operasi `push`, `pop`, `peek`, `is_empty`, `size`, dan `kosongkan`, semuanya O(1)).

| Kode | Fitur | Menu | Keterangan |
|------|-------|------|------------|
| U1 | Rekam aksi ke stack | otomatis | `rekam_undo()` dipanggil setelah Tambah Buku (F1), Update Status (F4), dan Hapus Buku (F6) berhasil. |
| U2 | Pembalikan per jenis aksi | otomatis | `balikkan_aksi()` membalik efek aksi sesuai jenisnya, lihat tabel di bawah. |
| U3 | Undo aksi terakhir | 10 | `undo_aksi_terakhir()` menampilkan aksi yang akan dibatalkan, meminta konfirmasi (y/n), lalu membatalkannya. |
| U4 | Catat UNDO di riwayat | otomatis | Setiap Undo yang berhasil dicatat sebagai aksi `UNDO` di riwayat. Catatan lama tidak dihapus. |
| U5 | Lihat aksi terakhir | 11 | `lihat_aksi_terakhir()` menampilkan aksi teratas stack tanpa mengeluarkannya. |

**Cara Undo membalik tiap aksi:**

| Aksi yang dilakukan | Yang dilakukan Undo | Data yang disimpan di stack |
|---------------------|---------------------|-----------------------------|
| Tambah buku | Buku dihapus dari koleksi | Kode buku |
| Update status | Status dikembalikan ke status lama | Status lama |
| Hapus buku | Buku dipulihkan di posisi semula, jadi urutan koleksi sama seperti sebelumnya | Data buku lengkap dan posisinya |

**Aturan dan validasi:**
- Jika stack kosong, program menampilkan pesan bahwa tidak ada aksi yang dapat dibatalkan.
- Undo hanya berjalan setelah petugas mengonfirmasi dengan `y`. Jika menjawab `n`, Undo dibatalkan dan stack tidak berubah.
- Jika buku yang akan dibalik sudah tidak ada di koleksi, Undo ditolak dan aksi tetap berada di stack.
- Setelah Undo berhasil, program menampilkan sisa aksi yang masih dapat dibatalkan.
- Aksi Layani Antrean (Tahap 4) mengosongkan stack Undo, karena aksi tersebut tidak dapat dibalik.

**Pengujian:** `python uji_fitur.py` (harus menampilkan "SEMUA PENGUJIAN LULUS").
## Tahap 4 - Antrean Pemesanan dengan Queue

Fitur antrean memakai struktur data **Queue** (FIFO: First In, First Out), sehingga pemesan yang masuk lebih dulu dilayani lebih dulu. Pemesan hanya bisa antre untuk buku yang sedang berstatus Dipinjam. Antrean berlaku untuk seluruh koleksi, jadi urutan layani mengikuti urutan masuk, apa pun bukunya.

**File:** `antrean.py` (class `Queue` berbasis `collections.deque` dengan operasi `enqueue`, `dequeue`, `front`, `is_empty`, `size`, `to_list`, dan `kosongkan`). `enqueue` dan `dequeue` bernilai O(1).

| Kode | Fitur | Menu | Keterangan |
|------|-------|------|------------|
| Q1 | Masuk antrean | 12 | `masuk_antrean()` mencatat nama pemesan dan waktu masuk. Elemen hanya menyimpan kode buku, nama pemesan, dan waktu masuk. |
| Q2 | Layani antrean | 13 | `layani_antrean()` menampilkan pemesan terdepan, meminta konfirmasi (y/n), lalu meminjamkan buku kepadanya. |
| Q3 | Lihat antrean | 14 | `lihat_antrean()` menampilkan seluruh antrean sesuai urutan masuk. |
| Q4 | Lihat terdepan | 14 | `lihat_terdepan()` menampilkan pemesan terdepan tanpa mengeluarkannya, tampil di bagian bawah menu 14. |
| Q5 | Hitung antrean | 14 | `hitung_antrean()` menampilkan jumlah pemesan yang menunggu, tampil di bagian bawah menu 14. |
| Q6 | Catat riwayat dan reset Undo | otomatis | `catat_dan_reset_undo()` dipanggil setelah layani berhasil. |

**Aturan dan validasi:**
- Kode buku harus ada di koleksi. Jika tidak, pendaftaran antrean ditolak.
- Buku berstatus Tersedia tidak perlu antre, jadi pendaftaran ditolak dan petugas diminta meminjamkan langsung.
- Nama yang sama tidak boleh mendaftar dua kali untuk buku yang sama (huruf besar/kecil tidak dibedakan). Nama yang sama boleh antre untuk buku yang berbeda.
- Pemesan terdepan baru dilayani jika bukunya sudah dikembalikan (berstatus Tersedia). Jika belum, antrean tidak berubah.
- Jika buku yang dipesan sudah dihapus dari koleksi, pesanan dikeluarkan dari antrean.
- Jika konfirmasi dijawab `n`, pelayanan dibatalkan dan antrean tidak berubah.
- Setelah layani berhasil, aksi `LAYANI` dicatat di riwayat dan stack Undo dikosongkan, karena aksi layani tidak dapat dibalik.

**Pengujian:** `python uji_fitur.py` (harus menampilkan "SEMUA PENGUJIAN LULUS").
## Rencana Berikutnya

Tree (kategori genre) dan Sorting.
