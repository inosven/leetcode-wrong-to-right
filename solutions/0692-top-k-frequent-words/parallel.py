from concurrent.futures import ProcessPoolExecutor
from collections import Counter
import heapq

def count_chunk(chunk):            # 子进程：一块单词 → Counter
    counter = Counter(chunk)
    return counter

def merge(c1, c2):                 # 两个 Counter → 一个
    for w,f in c2.items():
        c1[w] = c1.get(w,0) + f
    return c1

def top_k(counter, k):             # 你今天写的堆，输入改成 Counter
    heap = []
    for w,f in counter.items():
        heap.append((-f,w))
    heapq.heapify(heap)
    ans = []
    for _ in range(k):
        _, w = heapq.heappop(heap)
        ans.append(w)
    return ans

def split(words,workers):
    if len(words) < workers:
        workers = len(words) 
    chunk_size = len(words)//workers
    start = 0
    chunks = []
    for i in range(workers-1):
        chunks.append(words[start:start+chunk_size])
        start += chunk_size
    chunks.append(words[start:])
    return chunks

def top_k_parallel(words, k, workers=4):
    chunks = split(words,workers)
    with ProcessPoolExecutor(max_workers=len(chunks)) as executor:
        counters = list(executor.map(count_chunk,chunks))
    merged =  counters[0]
    for counter in counters[1:]:
        merged = merge(merged,counter)
    return top_k(merged,k)

if __name__ == "__main__":
    words = ["the","day","is","sunny","the","the","the","sunny","is","is"]
    k = 4
    workers =4
    print(top_k_parallel(words,k,workers))          # 拿单机版对拍