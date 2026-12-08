# NIM  : 22615054
# Nama : Diza Alfiyya Yusnadi
# Soal 2 - Nota Pembelian Paket Praktikum

def cetak_nota(produk, jumlah):
    nama, harga = produk
    subtotal = harga * jumlah

    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0
    bayar = subtotal - diskon

    print(f"{'Nama Paket':<10}: {nama}")
    print(f"{'Jumlah':<10}: {jumlah:>15d}")
    print(f"{'Harga':<10}: {harga:>15,.2f}")
    print(f"{'Subtotal':<10}: {subtotal:>15,.2f}")
    print(f"{'Diskon':<10}: {diskon:>15,.2f}")
    print(f"{'Bayar':<10}: {bayar:>15,.2f}")


print("=== Uji A ===")
cetak_nota(("Paket data", 25000), 5)

print("\n=== Uji B ===")
cetak_nota(("Paket laptop", 25000), 6)

print("\n=== Uji C ===")
cetak_nota(("Paket kuota", 37500.50), 4)