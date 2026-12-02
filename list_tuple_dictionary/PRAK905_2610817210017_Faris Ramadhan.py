n = int(input())
stock = {}
for i in range(n):
    name, total = input().split()
    stock[name] = int(total)

m = int(input())
for i in range(m):
    name, total = input().split()
    total = int(total)
    if name not in stock:
        print("Barang", name, "tidak ada")
    elif stock[name] < total:
        print("Stok", name, "tidak cukup")
    else:
        stock[name] -= total
        print(f"Terjual {name} {total}, sisa {stock[name]}")

print("Stok akhir :", stock)