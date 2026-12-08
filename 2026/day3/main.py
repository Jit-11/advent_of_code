def main():
    path = r"C:\Users\Rock\Desktop\Advent\day3\input.txt"
    with open(path, 'r') as file:
        inp = [list(val.strip("\n")) for val in file.readlines()]

    row, col = len(inp), len(inp[0])
    count = 0
    print(row, col)
    for r in range(row):
        for c in range(col):
            if inp[r][c] == '#':
                for k in range(1, min(row-r, col-c)):
                    if inp[r+k][c] == '#' and inp[r][c+k] == '#' and inp[r+k][c+k] == '#':
                        count += 1
    print(count)

    return None


if __name__ == "__main__":
    main()
