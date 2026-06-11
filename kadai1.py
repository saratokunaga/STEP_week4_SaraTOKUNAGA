import sys
import collections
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


    # Homework #1: Find the shortest path.
    # 'start': A title of the start page.
    # 'goal': A title of the goal page.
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


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: %s pages_file links_file" % sys.argv[0])
        exit(1)
    
    wikipedia = Wikipedia(sys.argv[1], sys.argv[2])

    # Homework #1
    start = time.time()
    wikipedia.find_shortest_path("池袋", "パレートの法則")
    print("Elapsed time: %.3f sec" % (time.time() - start))
