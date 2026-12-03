def baca_angka_positif(pesan):
    """Meminta input bilangan bulat tidak negatif."""
    while True:
        try:
            angka = int(input(pesan))

            if angka < 0:
                print("Input tidak boleh negatif!")
                continue

            return angka

        except ValueError:
            print("Input tidak valid! Masukkan bilangan bulat.")


def hitung_diskon(total):
    """Menghitung nominal diskon dan total pembayaran."""
    if total < 0:
        raise ValueError("Total tidak boleh negatif.")

    if total >= 100000:
        persen = 10
    elif total >= 50000:
        persen = 5
    else:
        persen = 0

    diskon = total * persen // 100
    total_bayar = total - diskon

    return diskon, total_bayar


def format_rupiah(angka):
    """Mengubah angka menjadi format mata uang Rupiah."""
    return "Rp{:,.0f}".format(angka).replace(",", ".")


def tampilkan_struk(jumlah_barang, total, diskon, total_bayar):
    """Menampilkan struk transaksi."""
    print("\n========== STRUK PEMBAYARAN ==========")
    print("Jumlah barang :", jumlah_barang)
    print("Total belanja :", format_rupiah(total))
    print("Diskon        :", format_rupiah(diskon))
    print("Total bayar   :", format_rupiah(total_bayar))
    print("======================================")


def transaksi_baru():
    """Memproses transaksi baru sampai pengguna memasukkan angka 0."""
    print("\n========== TRANSAKSI BARU ==========")
    print("Masukkan harga barang.")
    print("Masukkan 0 jika transaksi selesai.")

    total = 0
    jumlah_barang = 0

    while True:
        harga = baca_angka_positif("Harga barang: ")

        if harga == 0:
            break

        total += harga
        jumlah_barang += 1

    diskon, total_bayar = hitung_diskon(total)

    tampilkan_struk(
        jumlah_barang,
        total,
        diskon,
        total_bayar
    )

    return total_bayar


def tampilkan_ringkasan(jumlah_transaksi, total_penjualan):
    """Menampilkan ringkasan transaksi selama program berjalan."""
    print("\n========== RINGKASAN HARI INI ==========")
    print("Jumlah transaksi :", jumlah_transaksi)
    print("Total penjualan  :", format_rupiah(total_penjualan))
    print("========================================")


def main():
    """Menjalankan menu utama program kasir."""
    jumlah_transaksi = 0
    total_penjualan = 0

    while True:
        print("\n========== PROGRAM KASIR ==========")
        print("1. Transaksi baru")
        print("2. Ringkasan hari ini")
        print("3. Keluar")

        pilihan = input("Pilih menu (1-3): ")

        if pilihan == "1":
            hasil = transaksi_baru()
            jumlah_transaksi += 1
            total_penjualan += hasil

        elif pilihan == "2":
            tampilkan_ringkasan(
                jumlah_transaksi,
                total_penjualan
            )

        elif pilihan == "3":
            print("\nTerima kasih telah menggunakan program kasir!")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()