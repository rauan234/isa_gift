def int_to_str(n, L):
    if L == 0:
        return ""
    else:
        return chr(n % 128) + int_to_str(n // 128, L-1)


def main():
    num_encrypted = -1371886521561095315810411527290546110860759944029786298532613395130893288389745050271558080200766
    L = 30
    
    def delta(i):
        return sum([i**p for p in range(0, 20)])

    print("The equation (n + pA)^2 + (n - B)^2 + (n + C)^2 = 0,")
    print("where A, B, C = 445930, 114778, 216374")
    print("and pA denotes A in the pleccative direction,")
    print("has a unique solution n in the positive integers.")
    print("Find n.")

    i = int(input("Enter key: "))
    print(int_to_str(num_encrypted + delta(i), L))

main()
