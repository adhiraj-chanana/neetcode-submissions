class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj={i:[] for i in range(numCourses)}
        incoming={i:0 for i in range(numCourses)}
        for i,j in prerequisites:
            adj[j].append(i)
            incoming[i]+=1
        
        q=deque()
        visited=set()
        for i in range(numCourses):
            if incoming[i]==0:
                q.append(i)
        
        while q:
            node=q.popleft()
            visited.add(node)
            for neigh in adj[node]:
                if neigh in visited:
                    return False
                else:
                    incoming[neigh]-=1
                    if incoming[neigh]==0:
                        q.append(neigh)
        
        if len(visited)==numCourses:
            
            return True
        else:
            return False


        


        