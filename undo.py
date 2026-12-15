"""
undo.py - Modul Undo (Tahap 3: Stack)

Setiap aksi yang mengubah koleksi (tambah, update status, hapus) direkam
sebagai satu entri pada Stack (LIFO), sehingga Undo selalu membatalkan
aksi yang paling terakhir. Stack ini terpisah dari riwayat: riwayat adalah
catatan permanen, stack hanyalah daftar kerja sementara.

Fitur: U1 rekam_undo, U2 balikkan_aksi, U3 undo_aksi_terakhir,
U4 catat UNDO di riwayat, U5 lihat_aksi_terakhir.
"""

import riwayat

JENIS_TAMBAH = "TAMBAH"
JENIS_UPDATE_STATUS = "UPDATE_STATUS"
JENIS_HAPUS = "HAPUS"


# ---------------------------------------------------------------------
# Struktur data: Stack
# ---------------------------------------------------------------------
class Stack:
    """Stack berbasis list Python; puncak stack = elemen terakhir list."""

    def __init__(self):
        self._data = []

    def push(self, entri):          # O(1)
        self._data.append(entri)

    def pop(self):                  # O(1)
        if self.is_empty():
            return None
        return self._data.pop()

    def peek(self):                 # O(1)
        if self.is_empty():
            return None
        return self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def kosongkan(self):
        self._data.clear()


stack_undo = Stack()


# ---------------------------------------------------------------------
# U1 - Rekam Aksi ke Stack
# ---------------------------------------------------------------------
def rekam_undo(jenis_aksi, kode_buku, data_pembalik=None):
    """
    Merekam satu aksi. data_pembalik berisi data minimum untuk membalik:
      TAMBAH        -> {} (cukup kode buku, pembaliknya: hapus buku)
      UPDATE_STATUS -> {"status_lama": ...}
      HAPUS         -> {"buku": <dict buku lengkap>, "indeks": <posisi>}
    """
    stack_undo.push({
        "jenis_aksi": jenis_aksi,
        "kode_buku": kode_buku,
        "data_pembalik": data_pembalik if data_pembalik is not None else {},
    })


# ---------------------------------------------------------------------
# U2 - Pembalikan Data per Jenis Aksi
# ---------------------------------------------------------------------
def balikkan_aksi(entri):
    """
    Membalik efek satu aksi pada koleksi.
    Mengembalikan (berhasil, judul_buku, keterangan).
    """
    import buku  # impor di dalam fungsi: buku.py juga mengimpor undo.py
    jenis = entri["jenis_aksi"]
    kode = entri["kode_buku"]
    data = entri["data_pembalik"]

    if jenis == JENIS_HAPUS:
        satu_buku = data["buku"]
        # sisipkan kembali di posisi semula agar urutan koleksi sama
        buku.koleksi_buku.insert(data["indeks"], satu_buku)
        return True, satu_buku["judul"], "Buku dipulihkan ke koleksi"

    indeks = buku.cari_indeks_by_kode(kode)
    if indeks == -1:
        return False, "", "Buku dengan kode '%s' sudah tidak ada." % kode
    satu_buku = buku.koleksi_buku[indeks]

    if jenis == JENIS_TAMBAH:
        buku.koleksi_buku.pop(indeks)
        return True, satu_buku["judul"], "Penambahan buku dibatalkan"
    if jenis == JENIS_UPDATE_STATUS:
        status_sekarang = satu_buku["status"]
        satu_buku["status"] = data["status_lama"]
        return True, satu_buku["judul"], ("Status dikembalikan: %s -> %s"
                                          % (status_sekarang,
                                             data["status_lama"]))
    return False, "", "Jenis aksi '%s' tidak dikenal." % jenis


def _deskripsi(entri):
    """Kalimat singkat tentang aksi yang akan dibatalkan."""
    jenis = entri["jenis_aksi"]
    kode = entri["kode_buku"]
    if jenis == JENIS_TAMBAH:
        return "Tambah buku %s (akan dihapus dari koleksi)" % kode
    if jenis == JENIS_UPDATE_STATUS:
        return ("Update status buku %s (akan kembali ke '%s')"
                % (kode, entri["data_pembalik"]["status_lama"]))
    if jenis == JENIS_HAPUS:
        return "Hapus buku %s (akan dipulihkan ke koleksi)" % kode
    return jenis


# ---------------------------------------------------------------------
# U3 - Undo Satu Aksi (+ U4 catat UNDO di riwayat)
# ---------------------------------------------------------------------
def undo_aksi_terakhir():
    """Membatalkan aksi teratas pada stack setelah konfirmasi petugas."""
    import buku
    print("\n--- UNDO AKSI TERAKHIR ---")
    entri = stack_undo.peek()
    if entri is None:
        print("[INFO] Tidak ada aksi yang dapat dibatalkan (stack kosong).")
        return

    print("Aksi yang akan dibatalkan: %s" % _deskripsi(entri))
    if not buku.minta_konfirmasi("Yakin ingin membatalkan aksi ini?"):
        print("[INFO] Undo dibatalkan.")
        return

    berhasil, judul, keterangan = balikkan_aksi(entri)
    if not berhasil:
        print("[GAGAL] %s" % keterangan)
        return
    stack_undo.pop()
    # U4: Undo dicatat sebagai aksi baru; catatan lama tidak dihapus
    riwayat.catat_riwayat(riwayat.AKSI_UNDO, entri["kode_buku"], judul,
                          "%s: %s" % (entri["jenis_aksi"], keterangan))
    print("[OK] Undo berhasil. %s (buku %s)." % (keterangan,
                                                 entri["kode_buku"]))
    print("Sisa aksi yang dapat dibatalkan: %d" % stack_undo.size())


# ---------------------------------------------------------------------
# U5 - Lihat Aksi Terakhir
# ---------------------------------------------------------------------
def lihat_aksi_terakhir():
    """Menampilkan aksi teratas tanpa mengeluarkannya dari stack."""
    print("\n--- AKSI TERAKHIR ---")
    entri = stack_undo.peek()
    if entri is None:
        print("[INFO] Tidak ada aksi yang dapat dibatalkan (stack kosong).")
        return
    print("  Jenis aksi : %s" % entri["jenis_aksi"])
    print("  Kode buku  : %s" % entri["kode_buku"])
    print("  Pembalikan : %s" % _deskripsi(entri))
    print("  Jumlah aksi pada stack: %d" % stack_undo.size())
