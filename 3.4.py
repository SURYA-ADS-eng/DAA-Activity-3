from collections import defaultdict, deque

def canFinish(numCourses, prerequisites):
    graph=defaultdict(list)
    indegree=[0]*numCourses
    
    for a, b in prerequisites:
        graph[b].append(a)
        indegree[a]+=1
    
    queue=deque([i for i in range(numCourses) if indegree[i]==0])
    count=0
    
    while queue:
        course=queue.popleft()
        count+=1
        for next_course in graph[course]:
            indegree[next_course]-=1
            if indegree[next_course]==0:
                queue.append(next_course)
    
    return count==numCourses

print(canFinish(2,[[1,0]]))       
print(canFinish(2,[[1,0],[0,1]]))  
