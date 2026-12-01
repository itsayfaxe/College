score = list(map(int, input().split()))

score.sort()
average = sum(score) / len(score)

print("Nilai urut:", score)
print(f"Tertinggi: {max(score)}")
print(f"Terendah: {min(score)}")
print(f"Rata-rata: {average:.2f}")