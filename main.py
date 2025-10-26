

def gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return abs(a)


def main():
    print("Программа вычисляет НОД двух чисел по алгоритму Евклида.")
    a = int(input("первое целое число: "))
    b = int(input("второе целое число: "))
    print(f"НОД({a}, {b}) = {gcd(a, b)}")


if __name__ == "__main__":
    main()
