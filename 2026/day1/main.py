from functools import cmp_to_key


def main():
    my_dict = {}
    path = r"C:\Users\Rock\Desktop\Advent\2026\day1\input.txt"
    with open(path, 'r') as file:
        inputs = [int(val.strip("\n")) for val in file.readlines()]

    for val in (inputs):
        x = my_dict.get(val, 0)
        my_dict[val] = (x+1)

    temp = []

    for key, val in my_dict.items():
        temp.append((val, key))

    def compare(a, b):
        if a[0] == b[0]:
            return 1 if b[1] > a[1] else -1

        return 1 if b[0] > a[0] else -1

    temp = sorted(temp, key=cmp_to_key(compare), reverse=True)

    ans = temp[0][1]*temp[1][1]*temp[2][1]
    print(ans)

    return None


if __name__ == "__main__":
    main()
