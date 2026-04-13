from collections import Counter
import heapq

def topKFrequent(nums, k):
    count=Counter(nums)
    heap=[]
    for num,freq in count.items():
        heapq.heappush(heap,(-freq, num)) 
    result=[]
    for _ in range(k):
        result.append(heapq.heappop(heap)[1])
    return result

print(topKFrequent([1,1,1,2,2,3], 2)) 
print(topKFrequent([1], 1))
