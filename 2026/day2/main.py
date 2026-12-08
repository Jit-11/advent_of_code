def main():
    path = r"C:\Users\Rock\Desktop\Advent\day2\input.txt"

    x = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

    with open(path, 'r') as file:
        val = [i.strip("\n") for i in file.readlines()]

    inp = val[0]
    cur = 'r'

    ans = 0

    for ch in inp:
        if ch == cur:
            ans += 6
        else:
            a = x[cur]
            b = x[ch]
            if b > a:
                ans += b-a
            else:
                ans += 6 - abs(a-b)
            cur = ch
    print(ans)


if __name__ == "__main__":
    main()
