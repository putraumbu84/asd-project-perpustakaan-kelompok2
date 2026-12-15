"""
main.py - Titik masuk program Sistem Perpustakaan Mini (Tahap 1 sampai 4)

Cara menjalankan:
    python main.py
"""

import antrean
import buku
import riwayat
import undo

LEBAR_GARIS = 46


def tampilkan_menu():
    """Mencetak menu utama ke terminal."""
    print()
    print("=" * LEBAR_GARIS)
    print("        SISTEM PERPUSTAKAAN MINI")
    print("=" * LEBAR_GARIS)
    print(" 1. Tambah Buku Baru")
    print(" 2. Tampilkan Semua Buku")
    print(" 3. Cari Buku")
    print(" 4. Update Status Buku (Pinjam/Kembali)")
    print(" 5. Filter Buku Berdasarkan Genre")
    print(" 6. Hapus Buku")
    print(" 7. Tampilkan Seluruh Riwayat")
    print(" 8. Riwayat per Buku")
    print(" 9. Riwayat Terbaru")
    print("10. Undo Aksi Terakhir")
    print("11. Lihat Aksi Terakhir")
    print("12. Masuk Antrean")
    print("13. Layani Antrean")
    print("14. Lihat Antrean")
    print(" 0. Keluar")
    print("=" * LEBAR_GARIS)


def jalankan_program():
    """Loop utama: tampilkan menu, jalankan fitur, kembali ke menu."""
    # Peta pilihan menu -> fungsi fitur
    daftar_fitur = {
        "1": buku.tambah_buku,
        "2": buku.tampilkan_semua_buku,
        "3": buku.cari_buku,
        "4": buku.update_status_buku,
        "5": buku.filter_buku_by_genre,
        "6": buku.hapus_buku,
        "7": riwayat.tampilkan_riwayat,
        "8": riwayat.riwayat_per_buku,
        "9": riwayat.riwayat_terbaru,
        "10": undo.undo_aksi_terakhir,
        "11": undo.lihat_aksi_terakhir,
        "12": antrean.masuk_antrean,
        "13": antrean.layani_antrean,
        "14": antrean.lihat_antrean,
    }

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (0-14): ").strip()

        if pilihan == "0":
            print("Terima kasih. Program selesai.")
            break
        if pilihan in daftar_fitur:
            daftar_fitur[pilihan]()
            input("\nTekan Enter untuk kembali ke menu...")
        else:
            print("[GAGAL] Pilihan tidak valid. Masukkan angka 0 sampai 14.")


if __name__ == "__main__":
    try:
        jalankan_program()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
