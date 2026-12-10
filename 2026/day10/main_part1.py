import argparse
import time
from collections import deque

parser = argparse.ArgumentParser()

parser.add_argument("--input", default="input.txt",
                    help="Enter relative path of input file")


def process_input():
    args = parser.parse_args()
    file_name = args.input
    inputs = []

    with open(file_name, 'r') as file:
        inp = []
        for val in file.readlines():
            if val == '\n':
                inputs.append(inp)
                inp = []
            else:
                inp.append(list(val.strip("\n")))
    inputs.append(inp)
    return inputs


def solve(grid: list[list[str]]):

    row, col = len(grid), len(grid[0])

    dp = [[1e9 for _ in range(col)] for _ in range(row)]

    starts = deque()

    for i in range(row):
        for j in range(col):
            if grid[i][j] == 'S':
                starts.append((i, j, 0))

    while len(starts) > 0:
        (i, j, dis) = starts.pop()

        if i+1 < row and (grid[i+1][j] == '.' or grid[i+1][j] == '@') and dp[i+1][j] > dis+1:
            dp[i+1][j] = dis+1
            starts.append((i+1, j, dis+1))
        if i-1 >= 0 and (grid[i-1][j] == '.' or grid[i-1][j] == '@') and dp[i-1][j] > dis+1:
            dp[i-1][j] = dis+1
            starts.append((i-1, j, dis+1))
        if j+1 < col and (grid[i][j+1] == '.' or grid[i][j+1] == '@') and dp[i][j+1] > dis+1:
            dp[i][j+1] = dis+1
            starts.append((i, j+1, dis+1))
        if j-1 >= 0 and (grid[i][j-1] == '.' or grid[i][j-1] == '@') and dp[i][j-1] > dis+1:
            dp[i][j-1] = dis+1
            starts.append((i, j-1, dis+1))
    ans = 0
    for i in range(row):
        for j in range(col):
            if grid[i][j] == '@':
                ans += dp[i][j]
    return ans


def main():
    inp = process_input()
    ans = 1
    for val in inp:
        ans = ans * (solve(val))

    print(ans)


if __name__ == "__main__":
    start = time.perf_counter()
    main()
    end = time.perf_counter()
    print(f"Time Taken: {end-start:.6f}")
