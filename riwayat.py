"""
riwayat.py - Modul riwayat aktivitas (Tahap 2: Doubly Linked List)

Setiap aktivitas (TAMBAH, PINJAM, KEMBALI, HAPUS, UNDO, LAYANI) dicatat
sebagai satu node pada Doubly Linked List. List menyimpan pointer head
(catatan terlama) dan tail (catatan terbaru), dan setiap node punya
pointer next dan prev.

Fitur: R1 catat_riwayat, R2 tampilkan_riwayat, R3 riwayat_per_buku,
R4 riwayat_terbaru.
"""

from datetime import datetime

AKSI_TAMBAH = "TAMBAH"
AKSI_PINJAM = "PINJAM"
AKSI_KEMBALI = "KEMBALI"
AKSI_HAPUS = "HAPUS"
AKSI_UNDO = "UNDO"
AKSI_LAYANI = "LAYANI"
DAFTAR_AKSI = [AKSI_TAMBAH, AKSI_PINJAM, AKSI_KEMBALI,
               AKSI_HAPUS, AKSI_UNDO, AKSI_LAYANI]


# ---------------------------------------------------------------------
# Struktur data: Node dan Doubly Linked List
# ---------------------------------------------------------------------
class NodeRiwayat:
    """Satu catatan riwayat. 'judul' disalin agar tetap terbaca walau
    bukunya kemudian dihapus dari koleksi."""

    def __init__(self, id_riwayat, waktu, aksi, kode_buku, judul, keterangan):
        self.id_riwayat = id_riwayat
        self.waktu = waktu
        self.aksi = aksi
        self.kode_buku = kode_buku
        self.judul = judul
        self.keterangan = keterangan
        self.next = None
        self.prev = None


class DoublyLinkedList:
    """Doubly Linked List dengan pointer head dan tail."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.jumlah = 0
        self._id_terakhir = 0

    def tambah_akhir(self, aksi, kode_buku, judul, keterangan):
        """
        Menambah node baru di akhir. O(1) karena langsung disambung ke tail
        (tanpa menelusuri list). Pada versi Singly tanpa tail, operasi ini
        O(n) karena harus berjalan dari head sampai node terakhir.
        """
        self._id_terakhir += 1
        waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        node = NodeRiwayat(self._id_terakhir, waktu, aksi, kode_buku,
                           judul, keterangan)
        if self.head is None:            # list masih kosong
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
        self.jumlah += 1
        return node

    def dari_awal(self):
        """Generator: node dari yang terlama ke terbaru (via next)."""
        sekarang = self.head
        while sekarang is not None:
            yield sekarang
            sekarang = sekarang.next

    def dari_akhir(self):
        """Generator: node dari yang terbaru ke terlama (via prev)."""
        sekarang = self.tail
        while sekarang is not None:
            yield sekarang
            sekarang = sekarang.prev

    def kosongkan(self):
        self.head = None
        self.tail = None
        self.jumlah = 0
        self._id_terakhir = 0


# Satu riwayat untuk seluruh program
riwayat_aktivitas = DoublyLinkedList()


# ---------------------------------------------------------------------
# Fungsi bantu tampilan
# ---------------------------------------------------------------------
def cetak_tabel_umum(judul_kolom, baris_data):
    """Mencetak tabel teks dengan lebar kolom dinamis."""
    lebar = []
    for i in range(len(judul_kolom)):
        terpanjang = len(judul_kolom[i])
        for baris in baris_data:
            terpanjang = max(terpanjang, len(baris[i]))
        lebar.append(terpanjang)
    garis = "+" + "+".join("-" * (w + 2) for w in lebar) + "+"

    def format_baris(isi):
        return "| " + " | ".join(isi[i].ljust(lebar[i])
                                 for i in range(len(isi))) + " |"

    print(garis)
    print(format_baris(judul_kolom))
    print(garis)
    for baris in baris_data:
        print(format_baris(baris))
    print(garis)


def _potong(teks, panjang_maks=30):
    if len(teks) <= panjang_maks:
        return teks
    return teks[:panjang_maks - 3] + "..."


def _cetak_node(daftar_node):
    kolom = ["ID", "Waktu", "Aksi", "Kode", "Judul", "Keterangan"]
    baris = [[str(n.id_riwayat), n.waktu, n.aksi, n.kode_buku,
              _potong(n.judul), _potong(n.keterangan, 40)]
             for n in daftar_node]
    cetak_tabel_umum(kolom, baris)


# ---------------------------------------------------------------------
# R1 - Catat Riwayat Otomatis
# ---------------------------------------------------------------------
def catat_riwayat(aksi, kode_buku, judul, keterangan):
    """Dipanggil otomatis oleh fitur lain setelah aksi berhasil."""
    return riwayat_aktivitas.tambah_akhir(aksi, kode_buku, judul, keterangan)


# ---------------------------------------------------------------------
# R2 - Tampilkan Seluruh Riwayat
# ---------------------------------------------------------------------
def hitung_ringkasan_aksi():
    """Mengembalikan dict {aksi: jumlah} untuk semua jenis aksi."""
    hitung = {aksi: 0 for aksi in DAFTAR_AKSI}
    for node in riwayat_aktivitas.dari_awal():
        hitung[node.aksi] += 1
    return hitung


def tampilkan_riwayat():
    """Menampilkan seluruh riwayat (terlama ke terbaru) dan ringkasannya."""
    print("\n--- RIWAYAT AKTIVITAS ---")
    if riwayat_aktivitas.head is None:
        print("[INFO] Belum ada riwayat aktivitas.")
        return
    _cetak_node(riwayat_aktivitas.dari_awal())
    hitung = hitung_ringkasan_aksi()
    ringkasan = " | ".join("%s: %d" % (a, hitung[a]) for a in DAFTAR_AKSI)
    print("Total catatan: %d" % riwayat_aktivitas.jumlah)
    print("Ringkasan aksi -> %s" % ringkasan)


# ---------------------------------------------------------------------
# R3 - Riwayat per Buku
# ---------------------------------------------------------------------
def riwayat_per_buku():
    """Menampilkan semua catatan milik satu kode buku (persis sama)."""
    import buku  # impor di dalam fungsi untuk menghindari impor melingkar
    print("\n--- RIWAYAT PER BUKU ---")
    kode = buku.minta_input_wajib("Masukkan kode buku")
    hasil = [n for n in riwayat_aktivitas.dari_awal() if n.kode_buku == kode]
    if len(hasil) == 0:
        print("[INFO] Tidak ada riwayat untuk buku dengan kode '%s'." % kode)
        return
    print("[OK] Ditemukan %d catatan untuk buku %s (%s):"
          % (len(hasil), kode, hasil[-1].judul))
    _cetak_node(hasil)


# ---------------------------------------------------------------------
# R4 - Riwayat Terbaru (N catatan)
# ---------------------------------------------------------------------
def validasi_n(teks):
    """(n_int, None) jika valid, atau (None, pesan_error)."""
    if not (teks.isascii() and teks.isdigit()) or int(teks) <= 0:
        return None, "Jumlah catatan (N) harus berupa angka bulat positif."
    return int(teks), None


def riwayat_terbaru():
    """Menampilkan N catatan terbaru, dimulai dari tail lewat pointer prev."""
    import buku
    print("\n--- RIWAYAT TERBARU ---")
    while True:
        teks = buku.minta_input_wajib("Tampilkan berapa catatan terbaru (N)")
        n, pesan_error = validasi_n(teks)
        if pesan_error:
            print("[GAGAL] %s" % pesan_error)
            continue
        break
    if riwayat_aktivitas.head is None:
        print("[INFO] Belum ada riwayat aktivitas.")
        return
    hasil = []
    for node in riwayat_aktivitas.dari_akhir():   # berhenti setelah N node
        hasil.append(node)
        if len(hasil) == n:
            break
    print("Menampilkan %d catatan terbaru (dari yang paling baru):"
          % len(hasil))
    _cetak_node(hasil)
