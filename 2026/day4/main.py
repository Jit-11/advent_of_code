def solve(s: str):
    st = set(s)

    N = len(s)

    s = list(s)

    for ind in range(1, N+1):
        found = True
        x = list(s[:ind])

        for i in range(ind, N):
            if x[i % ind] == '?':
                x[i % ind] = s[i]
            elif (x[i % ind] != '?' and s[i] == '?') or (s[i] == x[i % ind]):
                continue
            else:
                found = False
                break

        if found:
            return ind

    return 0


def main():
    path = r"C:\Users\Rock\Desktop\Advent\day4\input.txt"
    ans = 0

    with open(path, 'r') as file:
        inp = [val.strip("\n") for val in file.readlines()]
        ans = 0

        for val in inp:
            ans += (solve(val))

        print(ans)
    return None


if __name__ == "__main__":
    main()
