n = int(input())
stok = {}
for i in range(n):
    nama, jumlah = input().split()
    stok[nama] = int(jumlah)

m = int(input())
for i in range(m):
    nama, jumlah = input().split()
    jumlah = int(jumlah)
    if nama not in stok:
        print("Barang", nama, "tidak ada")
    elif stok[nama] < jumlah:
        print("Stok", nama, "tidak cukup")
    else:
        stok[nama] -= jumlah
        print(f"Terjual {nama} {jumlah}, sisa {stok[nama]}")

print("Stok akhir :", stok)