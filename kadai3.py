#まだ全然できてないです

import sys
import collections
import heapq
import time

class Wikipedia:

    # Initialize the graph of pages.
    def __init__(self, pages_file, links_file):

        # A mapping from a page ID (integer) to the page title.
        # For example, self.titles[1234] returns the title of the page whose
        # ID is 1234.
        self.titles = {}

        self.title_to_id = {}

        # A set of page links.
        # For example, self.links[1234] returns an array of page IDs linked
        # from the page whose ID is 1234.
        self.links = {}

        # Read the pages file into self.titles.
        # self.titles = {5: "アンパサンド", 10: "言語", 11: "日本語"... }
        # self.links = {5: [], 10: [], 11: [],...}
        with open(pages_file) as file:
            for line in file:
                (id, title) = line.rstrip().split(" ") 
                id = int(id)
                assert not id in self.titles, id
                self.titles[id] = title
                self.links[id] = []
                self.title_to_id[title] = id
        print("Finished reading %s" % pages_file)

        # Read the links file into self.links.
        # self.links = {5: [12, 15, 20], 10: [17], ... }
        with open(links_file) as file:
            for line in file:
                (src, dst) = line.rstrip().split(" ")
                (src, dst) = (int(src), int(dst))
                assert src in self.titles, src
                assert dst in self.titles, dst
                self.links[src].append(dst)
        print("Finished reading %s" % links_file)
        print()


    # Homework #3 (optional):
    # Search the longest path with heuristics.
    # 'start': A title of the start page.
    # 'goal': A title of the goal page.
    def find_longest_path(self, start, goal):

        #ノードの値をidにする
        start_id = self.title_to_id[start]
        goal_id = self.title_to_id[goal]
        queue = collections.deque([start_id])

        visited = {}
        visited[start_id] = "stop"

        answer = 0


        while queue:
            node = queue.pop()

            if node == goal_id:
                while node != "stop":
                    answer += 1
                    node = visited[node]
                print("The answer is")
                print(answer)
                return answer
            
            else:
                for next_node in self.links[node]:
                    if next_node not in visited:
                        if next_node != goal_id:
                            queue.append(next_node)
                            visited[next_node] = node
                        else:
                            queue.appendleft(next_node)
                            visited[next_node] = node
        
        print("There is no path from start to goal")
        return []

    def dfs (node, path):
        stack = collections.deque
        if goal_id not in self.links[node]:
            for next_node in self.links[node]:
                
                dfs(next_node, path)

        else:
    
    def find_shortest_path(self, start, goal):

        #ノードの値をidにする
        start_id = self.title_to_id[start]
        goal_id = self.title_to_id[goal]
        queue = collections.deque([start_id])

        visited = {}
        visited[start_id] = "stop"

        answer = []

        #start_id = 1, goal_id = 5
        #self.links = {1: [2, 3], 2: [3, 4], 3: [], 4: [5] }
        #queue = [1] -> [2, 3] -> [3, 4] -> [4] -> [5]
        #visited = {1: "stop", 2: 1, 3: 1, 4: 2, 5: 4}
        #answer = [E, D, B, A] -> [A, B, D, E]

        while queue:
            node = queue.popleft()

            if node == goal_id:
                while node != "stop":
                    answer.append(self.titles[node])
                    node = visited[node]
                answer.reverse()
                print("The shortest path is")
                print(answer)
                return answer
            
            else:
                for next_node in self.links[node]:
                    if next_node not in visited:
                        queue.append(next_node)
                        visited[next_node] = node
        
        print("There is no path from start to goal")
        return []



    # Helper function for Homework #3:
    # Please use this function to check if the found path is well formed.
    # 'path': An array of page IDs that stores the found path.
    #     path[0] is the start page. path[-1] is the goal page.
    #     path[0] -> path[1] -> ... -> path[-1] is the path from the start
    #     page to the goal page.
    # 'start': A title of the start page.
    # 'goal': A title of the goal page.
    def assert_path(self, path, start, goal):
        assert(start != goal)
        assert(len(path) >= 2)
        assert(self.titles[path[0]] == start)
        assert(self.titles[path[-1]] == goal)
        for i in range(len(path) - 1):
            assert(path[i + 1] in self.links[path[i]])
        visited = {}
        for node in path:
            assert(node not in visited)
            visited[node] = True


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: %s pages_file links_file" % sys.argv[0])
        exit(1)

    wikipedia = Wikipedia(sys.argv[1], sys.argv[2])
    # Homework #3 (optional)
    start = time.time()
    wikipedia.find_longest_path("渋谷", "池袋")
    print("Elapsed time: %.3f sec" % (time.time() - start))
