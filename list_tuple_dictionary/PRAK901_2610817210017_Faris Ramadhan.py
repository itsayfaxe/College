shopping = input().split(", ")
add = input()
buy = input()

shopping.append(add)
if buy in shopping:
    shopping.remove(buy)
else:
    print(buy, "tidak ada di shopping")

print("Daftar belanja :", shopping)
print("Jumlah barang :", len(shopping))
