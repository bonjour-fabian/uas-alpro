def faktorial(n):
    if n == 1:
        return 1
    else:
        return n * faktorial(n-1)

n = int(input("Masukkan angka: "))
y = 0

for i in range(1, n+1, 2):
    y += faktorial(i)

print(f"y = {y}")