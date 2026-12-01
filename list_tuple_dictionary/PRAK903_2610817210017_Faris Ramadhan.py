n = int(input())
kota = []
for i in range(n):
    nama, lintang, bujur = input().split()
    kota.append((nama, float(lintang), float(bujur)))

for nama, lintang, bujur in kota:
    print(f"{nama} : lintang {lintang}, bujur {bujur}")
print("Tujuan pertama :", kota[0])