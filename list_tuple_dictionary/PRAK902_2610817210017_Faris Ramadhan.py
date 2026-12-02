value = list(map(int, input().split()))
value.sort()

print("Nilai urut :", value)
print("Tertinggi :", max(value))
print("Terendah :", min(value))
print(f"Rata-rata : {sum(value) / len(value):.2f}")
