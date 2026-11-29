def stars_and_bars(n: int, k: int) -> list[str]:
    if not isinstance(n, int) or not isinstance(k, int):
        raise Exception("n и k должны быть целыми числами")
    if n < 1 or k < 0:
        raise Exception("n должно быть не меньше 1, k — не меньше 0")
    distr = delaem_raspredelenie(n, k)
    result = []
    for i in distr:
        line = ""
        for j in i:
            line += "*" * j + "|"
        result.append(line[:-1])
    return result


def delaem_raspredelenie(n, k):
    if k == 0:
        return [[0] * n]
    if n == 1:
        return [[k]]

    stavim_peregorodku = delaem_raspredelenie(n - 1, k)
    kladem_v_yaschik = delaem_raspredelenie(n, k - 1)

    result = []

    for i in range(len(stavim_peregorodku)):
        result.append([0] + stavim_peregorodku[i])

    for i in range(len(kladem_v_yaschik)):
        temp = [kladem_v_yaschik[i][j] for j in range(len(kladem_v_yaschik[i]))]
        temp[0] += 1
        result.append(temp)

    return result


def main():

    n = 3
    k = 2
    print(f"Распределения {k} предметов по {n} ящикам:")
    for item in stars_and_bars(n, k):
        print(item)

    print()

    n = 1
    k = 4
    print(f"Распределения {k} предметов по {n} ящикам:")
    for item in stars_and_bars(n, k):
        print(item)

    print()


    n = 4
    k = 0
    print(f"Распределения {k} предметов по {n} ящикам:")
    for item in stars_and_bars(n, k):
        print(item)

    print()


    n = 2
    k = 3
    print(f"Распределения {k} предметов по {n} ящикам:")
    for item in stars_and_bars(n, k):
        print(item)

    print()


    n = 4
    k = 1
    print(f"Распределения {k} предметов по {n} ящикам:")
    for item in stars_and_bars(n, k):
        print(item)

    print()


    n = 3
    k = 3
    print(f"Распределения {k} предметов по {n} ящикам:")
    for item in stars_and_bars(n, k):
        print(item)


if __name__ == "__main__":
    main()
