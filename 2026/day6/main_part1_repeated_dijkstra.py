import heapq
import re
import argparse
import time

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
        min_pq = []
        heapq.heappush(min_pq, (0, src))

        dis = [1e9] * N
        dis[src] = 0

        while min_pq:
            distance, node = heapq.heappop(min_pq)

            if distance > dis[node]:
                continue

            for ng in graph.get(node, []):
                new_dist = distance + 1

                if dis[ng] > new_dist:
                    dis[ng] = new_dist
                    heapq.heappush(min_pq, (new_dist, ng))

        v = max(x for x in dis if x != 1e9)
        if val > v:
            ids = src
            val = v
    print(ids, val)


if __name__ == "__main__":
    start = time.perf_counter()
    main()
    end = time.perf_counter()
    print(f"Time Taken: {end-start:.6f}")
