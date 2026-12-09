from collections import deque


def dec_to_oct(num: int, base: int):
    if base == 0 or base == 1:
        return num

    stk = deque()

    while num > 0:

        stk.append(num % base)
        num = num//base

    num = 0

    while len(stk) >= 1:
        num = num*10 + stk.pop()

    return num


def rep(num: int, frm: int, to: int):
    if num == 0:
        return to if frm == 0 else 0

    ans = 0
    temp = []

    while num > 0:
        temp.append(num % 10)
        num = num//10

    temp.reverse()

    for ind in range(len(temp)):
        if temp[ind] == frm:
            temp[ind] = to
        ans = ans*10 + temp[ind]

    return ans


def find(s: str):
    if s.isdigit():
        return ('num', int(s))
    elif '*' in s:
        return ('mul', int(s[1]))
    elif '/' in s:
        return ('div', int(s[1]))
    elif s == 'oct':
        return ('con', 8)
    elif '->' in s:
        a, b = s.split('->')
        return ('tf', (int(a), int(b)))
    else:
        return ('rm', 0)


def main():
    path = r"C:\Users\Rock\Desktop\Advent\2026\day5\input.txt"
    inp = ""

    with open(path, 'r') as file:

        inp = file.readline().split(sep=' ')
        inp = [val.removeprefix("[").removesuffix("]") for val in inp]

    N = len(inp)

    dp = [False]*10000

    stack = [0]

    while stack:

        val = stack.pop()

        if dp[val]:
            continue

        dp[val] = True

        for i in range(N):

            op, num = find(inp[i])

            if op == 'mul':
                new_val = val * num
            elif op == 'div':
                new_val = val // num
            elif op == 'num':
                new_val = val * 10 + num
            elif op == 'rm':
                new_val = val // 10
            elif op == 'tf':
                new_val = rep(num=val, frm=num[0], to=num[1])
            else:
                new_val = dec_to_oct(num=val, base=8)

            if 0 <= new_val < 10000 and not dp[new_val]:
                stack.append(new_val)
    ans = 0

    for ind in range(10000):
        if dp[ind]:
            ans += ind

    print(ans)


if __name__ == "__main__":
    main()
