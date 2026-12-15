"""
antrean.py - Modul antrean pemesanan buku (Tahap 4: Queue)

Pemesan untuk buku yang sedang berstatus Dipinjam masuk ke antrean (FIFO).
Elemen antrean hanya menyimpan kode_buku, nama_pemesan, dan waktu_masuk,
karena status dan judul buku bisa berubah saat menunggu sehingga selalu
dibaca dari koleksi pada saat dibutuhkan.

Fitur: Q1 masuk_antrean, Q2 layani_antrean, Q3 lihat_antrean,
Q4 lihat_terdepan, Q5 hitung_antrean, Q6 catat_dan_reset_undo.
"""

from collections import deque
from datetime import datetime

import buku
import riwayat
import undo


# ---------------------------------------------------------------------
# Struktur data: Queue
# ---------------------------------------------------------------------
class Queue:
    """Queue berbasis collections.deque (enqueue dan dequeue sama-sama O(1))."""

    def __init__(self):
        self._data = deque()

    def enqueue(self, elemen):      # O(1)
        self._data.append(elemen)

    def dequeue(self):              # O(1)
        if self.is_empty():
            return None
        return self._data.popleft()

    def front(self):                # O(1)
        if self.is_empty():
            return None
        return self._data[0]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def to_list(self):              # O(n), hanya untuk tampilan
        return list(self._data)

    def kosongkan(self):
        self._data.clear()


antrean_pemesan = Queue()


def _judul_buku(kode):
    indeks = buku.cari_indeks_by_kode(kode)
    return buku.koleksi_buku[indeks]["judul"] if indeks != -1 else "(buku sudah tidak ada)"


# ---------------------------------------------------------------------
# Q1 - Masuk Antrean
# ---------------------------------------------------------------------
def masuk_antrean():
    """Mendaftarkan pemesan untuk buku yang sedang Dipinjam."""
    print("\n--- MASUK ANTREAN ---")
    kode = buku.minta_input_wajib("Masukkan kode buku yang dipesan")
    indeks = buku.cari_indeks_by_kode(kode)
    if indeks == -1:
        print("[GAGAL] Buku dengan kode '%s' tidak ditemukan dalam koleksi."
              % kode)
        return
    satu_buku = buku.koleksi_buku[indeks]
    if satu_buku["status"] == buku.STATUS_TERSEDIA:
        print("[GAGAL] Buku '%s' berstatus Tersedia, tidak perlu antre. "
              "Silakan pinjam langsung." % satu_buku["judul"])
        return

    nama = buku.minta_input_wajib("Masukkan nama pemesan")
    for elemen in antrean_pemesan.to_list():
        if elemen["kode_buku"] == kode and \
                elemen["nama_pemesan"].lower() == nama.lower():
            print("[GAGAL] %s sudah ada dalam antrean buku %s."
                  % (nama, kode))
            return

    antrean_pemesan.enqueue({
        "kode_buku": kode,
        "nama_pemesan": nama,
        "waktu_masuk": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    })
    print("[OK] %s masuk antrean buku '%s'. Posisi antrean: %d."
          % (nama, satu_buku["judul"], antrean_pemesan.size()))


# ---------------------------------------------------------------------
# Q6 - Catat Riwayat dan Reset Undo setelah Layani
# ---------------------------------------------------------------------
def catat_dan_reset_undo(elemen, judul):
    """Dipanggil hanya setelah layani berhasil."""
    riwayat.catat_riwayat(
        riwayat.AKSI_LAYANI, elemen["kode_buku"], judul,
        "Dipinjam oleh %s (dari antrean)" % elemen["nama_pemesan"])
    # Aksi layani tidak dapat dibalik, dan aksi sebelumnya bisa bergantung
    # pada keadaan sebelum antrean diproses, sehingga stack dikosongkan.
    undo.stack_undo.kosongkan()


# ---------------------------------------------------------------------
# Q2 - Layani Antrean
# ---------------------------------------------------------------------
def layani_antrean():
    """Melayani pemesan terdepan: buku dipinjamkan kepadanya."""
    print("\n--- LAYANI ANTREAN ---")
    elemen = antrean_pemesan.front()
    if elemen is None:
        print("[INFO] Antrean kosong, tidak ada pemesan yang dilayani.")
        return

    indeks = buku.cari_indeks_by_kode(elemen["kode_buku"])
    if indeks == -1:
        antrean_pemesan.dequeue()
        print("[INFO] Buku %s sudah tidak ada di koleksi. Pesanan %s "
              "dikeluarkan dari antrean." % (elemen["kode_buku"],
                                             elemen["nama_pemesan"]))
        return
    satu_buku = buku.koleksi_buku[indeks]

    print("Pemesan terdepan:")
    print("  Nama pemesan : %s" % elemen["nama_pemesan"])
    print("  Kode buku    : %s" % elemen["kode_buku"])
    print("  Judul        : %s" % satu_buku["judul"])
    print("  Status buku  : [%s]" % satu_buku["status"].upper())

    if satu_buku["status"] != buku.STATUS_TERSEDIA:
        print("[GAGAL] Buku '%s' belum dikembalikan, pemesan belum dapat "
              "dilayani. Antrean tidak berubah." % satu_buku["judul"])
        return
    if not buku.minta_konfirmasi("Pinjamkan buku ini kepada %s?"
                                 % elemen["nama_pemesan"]):
        print("[INFO] Pelayanan dibatalkan. Antrean tidak berubah.")
        return

    antrean_pemesan.dequeue()
    satu_buku["status"] = buku.STATUS_DIPINJAM
    catat_dan_reset_undo(elemen, satu_buku["judul"])
    print("[OK] Buku '%s' dipinjamkan kepada %s."
          % (satu_buku["judul"], elemen["nama_pemesan"]))
    print("[INFO] Riwayat LAYANI dicatat. Aksi sebelumnya tidak dapat "
          "di-Undo lagi.")


# ---------------------------------------------------------------------
# Q3 - Lihat Antrean (+ Q4 dan Q5 sebagai ringkasan)
# ---------------------------------------------------------------------
def hitung_antrean():
    """Q5: jumlah pemesan yang sedang menunggu."""
    return antrean_pemesan.size()


def lihat_terdepan():
    """Q4: pemesan terdepan tanpa mengeluarkannya. None jika kosong."""
    return antrean_pemesan.front()


def lihat_antrean():
    """Menampilkan seluruh antrean sesuai urutan masuk."""
    print("\n--- DAFTAR ANTREAN ---")
    if antrean_pemesan.is_empty():
        print("[INFO] Antrean kosong.")
        return
    baris = []
    for nomor, e in enumerate(antrean_pemesan.to_list(), start=1):
        baris.append([str(nomor), e["nama_pemesan"], e["kode_buku"],
                      _judul_buku(e["kode_buku"]), e["waktu_masuk"]])
    riwayat.cetak_tabel_umum(
        ["No", "Pemesan", "Kode", "Judul", "Waktu Masuk"], baris)
    depan = lihat_terdepan()
    print("Jumlah antrean: %d | Terdepan: %s (buku %s)"
          % (hitung_antrean(), depan["nama_pemesan"], depan["kode_buku"]))
