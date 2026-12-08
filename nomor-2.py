def generate_row(n, is_reverse):
    if is_reverse == "True" or is_reverse == "true":
        for i in range(n, 0, -1):
            print(i, end=" ")
    elif is_reverse == "False" or is_reverse == "false":
        for i in range(1, n+1, 1):
            print(i, end=" ")

n = int(input("Banyak suku = "))
is_reverse = input("Reverse? ")

generate_row(n, is_reverse)