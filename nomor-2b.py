def generate_row(n, is_reverse):
    if is_reverse % 2 == 0:
        for i in range(n, 0, -1):
            print(i, end=" ")
    else:
        for i in range(1, n+1, 1):
            print(i, end=" ")

baris = int(input("baris = "))
kolom = int(input("kolom = "))

for i in range(1, baris+1):
    generate_row(kolom, i)
    print()