import heapq

def cookies(k, A):
    heapq.heapify(A)
    pasos = 0

    while A[0] < k:
        if len(A) < 2:
            return -1
        primera = heapq.heappop(A)
        segunda = heapq.heappop(A)
        heapq.heappush(A, primera + 2 * segunda)
        pasos += 1

    return pasos

n, k = map(int, input().split())
A = list(map(int, input().split()))

print(cookies(k, A))