n = int(input())
city = []
for i in range(n):
    name, latitude, longitude = input().split()
    city.append((name, float(latitude), float(longitude)))
print()

for name, latitude, longitude in city:
    print(f"{name} : lintang {latitude}, bujur {longitude}")
print("Tujuan pertama :", city[0])