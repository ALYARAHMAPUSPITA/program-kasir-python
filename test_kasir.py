from kasir import hitung_diskon


def test_hitung_diskon():
    """Menguji perhitungan diskon dengan beberapa kasus."""

    kasus_uji = [
        (0, 0, 0),
        (10000, 0, 10000),
        (49999, 0, 49999),
        (50000, 2500, 47500),
        (60000, 3000, 57000),
        (99999, 4999, 95000),
        (100000, 10000, 90000),
        (150000, 15000, 135000)
    ]

    for total, diskon_harapan, bayar_harapan in kasus_uji:
        diskon, bayar = hitung_diskon(total)

        if diskon == diskon_harapan and bayar == bayar_harapan:
            print(
                f"LULUS: Total {total}, "
                f"Diskon {diskon}, Bayar {bayar}"
            )
        else:
            print(
                f"GAGAL: Total {total}, "
                f"Diskon {diskon}, Bayar {bayar}"
            )


if __name__ == "__main__":
    test_hitung_diskon()