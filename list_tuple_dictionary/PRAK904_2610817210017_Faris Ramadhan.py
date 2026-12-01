n = int(input())
stok = {}
for i in range(n):
    nama, jumlah = input().split()
    stok[nama] = int(jumlah)
cari = input()

for nama, jumlah in stok.items():
    print(nama, ":", jumlah)

if cari in stok:
    print("Stok", cari, "saat ini :", stok[cari])
else:
    print("Barang", cari, "tidak ada di gudang")