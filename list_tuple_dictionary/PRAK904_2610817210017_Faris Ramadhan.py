n = int(input())
stock = {}
for i in range(n):
    name, total = input().split()
    stock[name] = int(total)
search = input()
print()

for name, total in stock.items():
    print(name, ":", total)

if search in stock:
    print("Stok", search, "saat ini :", stock[search])
else:
    print("Barang", search, "tidak ada di gudang")