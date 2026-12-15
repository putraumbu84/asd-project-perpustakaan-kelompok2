"""
uji_fitur.py - Pengujian otomatis Tahap 1 sampai 4

Cara menjalankan:
    python uji_fitur.py

Fungsi input() diganti dengan jawaban terskrip sehingga seluruh alur menu
dapat diuji tanpa mengetik manual. Jika semua asersi lolos, program
mencetak "SEMUA PENGUJIAN LULUS".
"""

import builtins
import contextlib
import io

import antrean
import buku
import main
import riwayat
import undo

DATA_AWAL = [
    ("BK001", "Algoritma dan Pemrograman", "Rinaldi Munir", "Teknologi", 2020),
    ("BK002", "Struktur Data dengan Python", "Budi Raharjo", "Teknologi", 2019),
    ("BK003", "Laskar Pelangi", "Andrea Hirata", "Fiksi", 2005),
    ("BK004", "Bumi", "Tere Liye", "Fiksi Ilmiah", 2014),
    ("BK005", "Sapiens", "Yuval Noah Harari", "Sejarah", 2017),
    ("BK006", "Pengantar Algoritma", "Thomas H. Cormen", "Teknologi", 2013),
    ("BK007", "Kosmos", "Carl Sagan", "Sains", 1980),
]


def siapkan_data(dipinjam=()):
    """Mengisi koleksi dengan data contoh; 'dipinjam' = daftar kode buku."""
    buku.koleksi_buku.clear()
    riwayat.riwayat_aktivitas.kosongkan()
    undo.stack_undo.kosongkan()
    antrean.antrean_pemesan.kosongkan()
    for data in DATA_AWAL:
        satu_buku = buku.buat_buku(*data)
        if satu_buku["kode_buku"] in dipinjam:
            satu_buku["status"] = buku.STATUS_DIPINJAM
        buku.koleksi_buku.append(satu_buku)


def jalankan(jawaban):
    """Menjalankan menu utama dengan input terskrip; mengembalikan output."""
    antrean = list(jawaban)
    keluaran = io.StringIO()
    input_asli = builtins.input
    builtins.input = lambda prompt="": antrean.pop(0)
    try:
        with contextlib.redirect_stdout(keluaran):
            main.jalankan_program()
    finally:
        builtins.input = input_asli
    assert not antrean, "Masih ada jawaban yang tidak terpakai: %r" % antrean
    return keluaran.getvalue()


def status_semua():
    return {b["kode_buku"]: b["status"] for b in buku.koleksi_buku}


def uji_tambah_buku():
    siapkan_data()
    # kode duplikat (beda huruf besar/kecil) ditolak, tahun tidak valid ditolak
    keluaran = jalankan(["1", "bk001", "BK008", "Judul Baru", "Penulis",
                         "Genre", "abc", "2035", "-5", "2000", "", "0"])
    assert "sudah digunakan" in keluaran
    assert keluaran.count("Tahun terbit") >= 3
    assert len(buku.koleksi_buku) == 8
    buku_baru = buku.koleksi_buku[-1]
    assert buku_baru["tahun_terbit"] == 2000
    assert buku_baru["status"] == "Tersedia"      # status otomatis


def uji_batal_di_tambah_buku():
    siapkan_data()
    keluaran = jalankan(["1", "BK008", "Judul", "batal", "", "0"])
    assert "Penambahan buku dibatalkan" in keluaran
    assert len(buku.koleksi_buku) == 7


def uji_tampil_semua():
    buku.koleksi_buku.clear()
    assert "Belum ada buku dalam koleksi." in jalankan(["2", "", "0"])
    siapkan_data(dipinjam=("BK003",))
    keluaran = jalankan(["2", "", "0"])
    assert "Total buku: 7 | Tersedia: 6 | Dipinjam: 1" in keluaran


def uji_cari_buku():
    siapkan_data()
    assert "Ditemukan 2 buku" in jalankan(["3", "2", "ALGORITMA", "", "0"])
    assert "tidak ditemukan" in jalankan(["3", "2", "matematika", "", "0"])
    assert "Buku ditemukan (1 hasil)" in jalankan(["3", "1", "BK004", "", "0"])
    assert "tidak ditemukan" in jalankan(["3", "1", "BK00", "", "0"])   # exact
    assert "tidak ditemukan" in jalankan(["3", "1", "bk004", "", "0"])  # case sensitive
    # kata 'batal' hanya membatalkan di F1; di F3 dianggap kata kunci biasa
    buku.koleksi_buku.append(buku.buat_buku("BK099", "Batal Sudah", "X", "Batal", 2000))
    assert "Ditemukan 1 buku" in jalankan(["3", "2", "batal", "", "0"])
    assert "(1 buku ditemukan)" in jalankan(["5", "batal", "", "0"])


def uji_update_status():
    siapkan_data(dipinjam=("BK003",))
    jalankan(["4", "BK002", "y", "", "4", "BK003", "y", "", "0"])
    assert status_semua()["BK002"] == "Dipinjam"
    assert status_semua()["BK003"] == "Tersedia"
    jalankan(["4", "BK001", "n", "", "0"])                # dibatalkan
    assert status_semua()["BK001"] == "Tersedia"
    assert "tidak ditemukan" in jalankan(["4", "ZZ", "", "0"])


def uji_filter_genre():
    siapkan_data()
    assert "(2 buku ditemukan)" in jalankan(["5", "FIKSI", "", "0"])
    assert "Tidak ada buku dengan genre" in jalankan(["5", "Horor", "", "0"])


def uji_hapus_buku():
    siapkan_data(dipinjam=("BK003",))
    keluaran = jalankan(["6", "BK003", "", "0"])
    assert "tidak dapat dihapus" in keluaran
    assert "Yakin ingin menghapus" not in keluaran   # cek status sebelum konfirmasi
    jalankan(["6", "BK007", "n", "", "0"])           # batal
    assert len(buku.koleksi_buku) == 7
    jalankan(["6", "BK005", "x", "y", "", "0"])      # 'x' diulang, 'y' hapus
    assert len(buku.koleksi_buku) == 6
    assert "BK005" not in status_semua()


def uji_menu_tidak_valid():
    siapkan_data()
    assert jalankan(["abc", "", "99", "0"]).count("Pilihan tidak valid") == 3

def uji_update_kode_persis():
    siapkan_data()
    assert "tidak ditemukan" in jalankan(["4", "bk002", "", "0"])
    assert status_semua()["BK002"] == "Tersedia"


def uji_validasi_tahun():
    assert buku.validasi_tahun("2000") == (2000, None)
    assert buku.validasi_tahun("abc")[0] is None
    assert buku.validasi_tahun("0")[0] is None
    assert buku.validasi_tahun("9999")[0] is None

 
def uji_filter_genre_sebagian():
    siapkan_data()
    assert "(1 buku ditemukan)" in jalankan(["5", "ilm", "", "0"])  


def uji_hapus_kode_persis():
    siapkan_data()
    assert "tidak ditemukan" in jalankan(["6", "bk005", "", "0"])
    assert len(buku.koleksi_buku) == 7
    
     

# ---------------------------------------------------------------------
# Tahap 2 - Riwayat (Doubly Linked List)
# ---------------------------------------------------------------------
def aksi_riwayat():
    return [n.aksi for n in riwayat.riwayat_aktivitas.dari_awal()]


def uji_riwayat_otomatis_dan_tampil():
    siapkan_data()
    assert "Belum ada riwayat" in jalankan(["7", "", "0"])
    jalankan(["1", "BK008", "Judul", "Penulis", "Genre", "2000", "",
              "4", "BK001", "y", "", "4", "BK001", "y", "", "6", "BK007", "y", "", "0"])
    assert aksi_riwayat() == ["TAMBAH", "PINJAM", "KEMBALI", "HAPUS"]
    # kasus: aksi yang dibatalkan petugas tidak dicatat
    jalankan(["4", "BK002", "n", "", "0"])
    assert riwayat.riwayat_aktivitas.jumlah == 4
    keluaran = jalankan(["7", "", "0"])
    assert "Total catatan: 4" in keluaran
    assert "TAMBAH: 1 | PINJAM: 1 | KEMBALI: 1 | HAPUS: 1" in keluaran


def uji_struktur_doubly_linked_list():
    siapkan_data()
    dll = riwayat.DoublyLinkedList()
    assert dll.head is None and dll.tail is None
    for i in range(3):
        dll.tambah_akhir("TAMBAH", "K%d" % i, "J", "x")
    assert dll.head.kode_buku == "K0" and dll.tail.kode_buku == "K2"
    assert dll.head.prev is None and dll.tail.next is None
    assert dll.tail.prev.kode_buku == "K1" and dll.head.next.kode_buku == "K1"
    assert [n.kode_buku for n in dll.dari_akhir()] == ["K2", "K1", "K0"]


def uji_riwayat_per_buku():
    siapkan_data()
    jalankan(["4", "BK001", "y", "", "4", "BK001", "y", "", "4", "BK002", "y", "", "0"])
    keluaran = jalankan(["8", "BK001", "", "0"])
    assert "Ditemukan 2 catatan" in keluaran
    assert "tidak ada riwayat" in jalankan(["8", "BK999", "", "0"]).lower()
    # judul disalin: riwayat buku yang sudah dihapus tetap terbaca
    jalankan(["6", "BK005", "y", "", "0"])
    assert "Sapiens" in jalankan(["8", "BK005", "", "0"])


def uji_riwayat_terbaru():
    siapkan_data()
    jalankan(["4", "BK001", "y", "", "4", "BK002", "y", "", "4", "BK003", "y", "", "0"])
    keluaran = jalankan(["9", "2", "", "0"])
    assert "Menampilkan 2 catatan terbaru" in keluaran
    assert keluaran.index("BK003") < keluaran.index("BK002")   # terbaru dulu
    assert "BK001" not in keluaran
    assert "Menampilkan 3 catatan terbaru" in jalankan(["9", "50", "", "0"])
    keluaran = jalankan(["9", "abc", "0", "-1", "1", "", "0"])
    assert keluaran.count("harus berupa angka bulat positif") == 3
    siapkan_data()
    assert "Belum ada riwayat" in jalankan(["9", "3", "", "0"])


# ---------------------------------------------------------------------
# Tahap 3 - Undo (Stack)
# ---------------------------------------------------------------------
def uji_struktur_stack():
    st = undo.Stack()
    assert st.is_empty() and st.peek() is None and st.pop() is None
    st.push("a"); st.push("b")
    assert st.peek() == "b" and st.size() == 2   # peek tidak mengeluarkan
    assert st.pop() == "b" and st.pop() == "a"   # LIFO


def uji_undo_tambah():
    siapkan_data()
    jalankan(["1", "BK008", "Judul", "Penulis", "Genre", "2000", "", "0"])
    assert len(buku.koleksi_buku) == 8
    keluaran = jalankan(["10", "y", "", "0"])
    assert "Undo berhasil" in keluaran
    assert len(buku.koleksi_buku) == 7 and "BK008" not in status_semua()


def uji_undo_update_status():
    siapkan_data()
    jalankan(["4", "BK002", "y", "", "0"])
    assert status_semua()["BK002"] == "Dipinjam"
    jalankan(["10", "y", "", "0"])
    assert status_semua()["BK002"] == "Tersedia"


def uji_undo_hapus_pada_indeks_semula():
    siapkan_data()
    asli = [dict(b) for b in buku.koleksi_buku]
    jalankan(["6", "BK003", "y", "", "0"])
    assert len(buku.koleksi_buku) == 6
    jalankan(["10", "y", "", "0"])
    assert buku.koleksi_buku == asli          # data lengkap dan urutan sama


def uji_undo_beruntun_lifo_dan_lihat_aksi():
    siapkan_data()
    jalankan(["4", "BK001", "y", "", "6", "BK007", "y", "", "0"])
    keluaran = jalankan(["11", "", "0"])
    assert "HAPUS" in keluaran and "BK007" in keluaran
    assert undo.stack_undo.size() == 2        # U5 tidak mengeluarkan entri
    jalankan(["10", "y", "", "0"])            # membatalkan HAPUS dulu
    assert "BK007" in status_semua() and status_semua()["BK001"] == "Dipinjam"
    jalankan(["10", "y", "", "0"])            # lalu update status
    assert status_semua()["BK001"] == "Tersedia"


def uji_undo_dicatat_di_riwayat_dan_batal():
    siapkan_data()
    jalankan(["4", "BK001", "y", "", "0"])
    jalankan(["10", "n", "", "0"])            # dibatalkan: tidak ada perubahan
    assert status_semua()["BK001"] == "Dipinjam" and undo.stack_undo.size() == 1
    jalankan(["10", "y", "", "0"])
    assert aksi_riwayat() == ["PINJAM", "UNDO"]   # catatan lama tidak dihapus


def uji_undo_stack_kosong():
    siapkan_data()
    assert "stack kosong" in jalankan(["10", "", "0"])
    assert "stack kosong" in jalankan(["11", "", "0"])
    assert len(buku.koleksi_buku) == 7 and riwayat.riwayat_aktivitas.jumlah == 0


# ---------------------------------------------------------------------
# Tahap 4 - Antrean (Queue)
# ---------------------------------------------------------------------
def uji_struktur_queue():
    q = antrean.Queue()
    assert q.is_empty() and q.front() is None and q.dequeue() is None
    q.enqueue(1); q.enqueue(2); q.enqueue(3)
    assert q.front() == 1 and q.size() == 3
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == [1, 2, 3]   # FIFO


def uji_masuk_antrean():
    siapkan_data(dipinjam=("BK001",))
    keluaran = jalankan(["12", "BK001", "Budi", "", "0"])
    assert "Posisi antrean: 1" in keluaran
    assert "tidak ditemukan" in jalankan(["12", "ZZ", "", "0"])
    assert "tidak perlu antre" in jalankan(["12", "BK002", "", "0"])
    assert "sudah ada dalam antrean" in jalankan(["12", "BK001", "budi", "", "0"])
    keluaran = jalankan(["12", "BK001", "", "Sari", "", "0"])   # nama kosong diulang
    assert "tidak boleh kosong" in keluaran
    assert antrean.antrean_pemesan.size() == 2


def uji_layani_fifo_dan_riwayat():
    siapkan_data(dipinjam=("BK001",))
    jalankan(["12", "BK001", "Budi", "", "12", "BK001", "Sari", "", "0"])
    # buku belum dikembalikan: gagal, antrean tidak berubah
    assert "belum dikembalikan" in jalankan(["13", "", "0"])
    assert antrean.antrean_pemesan.size() == 2
    jalankan(["4", "BK001", "y", "", "0"])            # dikembalikan
    jalankan(["13", "n", "", "0"])                    # dibatalkan
    assert antrean.antrean_pemesan.size() == 2 and status_semua()["BK001"] == "Tersedia"
    keluaran = jalankan(["13", "y", "", "0"])
    assert "dipinjamkan kepada Budi" in keluaran      # FIFO: Budi dulu
    assert antrean.antrean_pemesan.size() == 1
    assert antrean.lihat_terdepan()["nama_pemesan"] == "Sari"
    assert status_semua()["BK001"] == "Dipinjam"
    assert aksi_riwayat()[-1] == "LAYANI"


def uji_layani_antrean_kosong_dan_lihat():
    siapkan_data()
    assert "Antrean kosong" in jalankan(["13", "", "0"])
    assert "Antrean kosong" in jalankan(["14", "", "0"])
    siapkan_data(dipinjam=("BK001",))
    jalankan(["12", "BK001", "Budi", "", "0"])
    keluaran = jalankan(["14", "", "0"])
    assert "Jumlah antrean: 1" in keluaran and "Budi" in keluaran


def uji_layani_mengosongkan_undo():
    siapkan_data(dipinjam=("BK001",))
    jalankan(["12", "BK001", "Budi", "", "4", "BK001", "y", "", "0"])
    assert undo.stack_undo.size() == 1
    jalankan(["13", "y", "", "0"])
    assert undo.stack_undo.size() == 0
    assert "stack kosong" in jalankan(["10", "", "0"])   # Undo tak bisa lagi


def uji_integrasi_alur_lengkap():
    siapkan_data()
    jalankan(["1", "BK008", "Buku Baru", "Penulis", "Genre", "2024", "",
              "4", "BK008", "y", "",
              "12", "BK008", "Budi", "", "12", "BK008", "Sari", "",
              "4", "BK008", "y", "",
              "13", "y", "", "0"])
    assert aksi_riwayat() == ["TAMBAH", "PINJAM", "KEMBALI", "LAYANI"]
    assert status_semua()["BK008"] == "Dipinjam"
    assert antrean.antrean_pemesan.size() == 1 and undo.stack_undo.is_empty()


if __name__ == "__main__":
    uji_tambah_buku()
    uji_batal_di_tambah_buku()
    uji_tampil_semua()
    uji_cari_buku()
    uji_update_status()
    uji_filter_genre()
    uji_hapus_buku()
    uji_menu_tidak_valid()
    uji_update_kode_persis()
    uji_validasi_tahun()
    uji_filter_genre_sebagian()
    uji_hapus_kode_persis()
    uji_riwayat_otomatis_dan_tampil()
    uji_struktur_doubly_linked_list()
    uji_riwayat_per_buku()
    uji_riwayat_terbaru()
    uji_struktur_stack()
    uji_undo_tambah()
    uji_undo_update_status()
    uji_undo_hapus_pada_indeks_semula()
    uji_undo_beruntun_lifo_dan_lihat_aksi()
    uji_undo_dicatat_di_riwayat_dan_batal()
    uji_undo_stack_kosong()
    uji_struktur_queue()
    uji_masuk_antrean()
    uji_layani_fifo_dan_riwayat()
    uji_layani_antrean_kosong_dan_lihat()
    uji_layani_mengosongkan_undo()
    uji_integrasi_alur_lengkap()
    print("SEMUA PENGUJIAN LULUS")
