import argparse
import re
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
        inputs = [val.strip("\n") for val in file.readlines()]
    return inputs


def main():
    inp = process_input()
    graph = {}
    st = set()

    for val in inp:
        temp = re.findall(r'\d+', val)
        key = int(temp[0])
        st.add(key)
        for ind in range(1, len(temp)):
            x = graph.get(key, [])
            x.append(int(temp[ind]))
            st.add(int(temp[ind]))
            graph[key] = x
            y = graph.get(int(temp[ind]), [])
            y.append(key)
            graph[int(temp[ind])] = y

    N = max(st)+1
    ids = 0
    val = 1e9

    for src in st:
        q = deque([src])

        dis = {node: float('inf') for node in st}
        dis[src] = 0
        dis[0] = 0

        while q:
            node = q.popleft()

            for ng in graph.get(node, []):

                if dis[ng] == float('inf'):
                    dis[ng] = dis[node] + 1
                    q.append(ng)

        eccentricity = max(dis.values())

        if eccentricity < val:
            ids = src
            val = eccentricity

    print(ids, val)


if __name__ == "__main__":
    start = time.perf_counter()
    main()
    end = time.perf_counter()
    print(f"Time Taken: {end-start:.6f}")
