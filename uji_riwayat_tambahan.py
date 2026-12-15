"""
uji_riwayat_tambahan.py - Pengujian tambahan Tahap 2 (riwayat)

Cara menjalankan:
    python uji_riwayat_tambahan.py
"""

import buku
import riwayat
from uji_fitur import siapkan_data, jalankan


def uji_riwayat_terbaru_satu_catatan():
    """N = 1 hanya menampilkan catatan paling baru."""
    siapkan_data()
    jalankan(["4", "BK001", "y", "", "4", "BK002", "y", "", "0"])
    keluaran = jalankan(["9", "1", "", "0"])
    assert "Menampilkan 1 catatan terbaru" in keluaran
    assert "BK002" in keluaran and "BK001" not in keluaran


def uji_ringkasan_aksi():
    """hitung_ringkasan_aksi() menghitung jumlah per jenis aksi."""
    siapkan_data()
    jalankan(["4", "BK001", "y", "", "4", "BK001", "y", "", "4", "BK002", "y", "", "0"])
    hitung = riwayat.hitung_ringkasan_aksi()
    assert hitung["PINJAM"] == 2 and hitung["KEMBALI"] == 1
    assert hitung["TAMBAH"] == 0 and hitung["HAPUS"] == 0


def uji_id_riwayat_berurutan():
    """id_riwayat bertambah 1 setiap catatan baru, mulai dari 1."""
    siapkan_data()
    jalankan(["4", "BK001", "y", "", "4", "BK002", "y", "", "0"])
    daftar_id = [n.id_riwayat for n in riwayat.riwayat_aktivitas.dari_awal()]
    assert daftar_id == [1, 2]


if __name__ == "__main__":
    uji_riwayat_terbaru_satu_catatan()
    uji_ringkasan_aksi()
    uji_id_riwayat_berurutan()
    print("PENGUJIAN TAMBAHAN RIWAYAT LULUS")
