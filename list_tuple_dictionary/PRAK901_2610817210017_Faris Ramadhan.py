shopping = input().split()
new = input()
shopping.append(new)
remove = input().strip()
if remove in shopping:
    shopping.remove(remove)
else:
    print(f"{remove} tidak ada di daftar.")
total = len(shopping)

print(f"Daftar belanja : {shopping}")
print(f"Jumlah barang : {total}")