class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # adjacency map
        courseToPres = defaultdict(list)
        for a,b in prerequisites:
            courseToPres[a].append(b)
        
        res = []
        processed = set()
        visited = set()
        def dfs(course):
            if course in processed:
                return True
            
            if course in visited:
                return False
            
            visited.add(course)
            for pre in courseToPres[course]:
                if not dfs(pre):
                    return False
            
            processed.add(course)
            res.append(course)
            return True
        
        for course in range(numCourses):
            if course not in visited:
                if not dfs(course):
                    return []
        
        return res