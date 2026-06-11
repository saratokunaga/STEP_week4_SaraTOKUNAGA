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


    # Homework #2: Calculate the page ranks and print the most popular pages.
    def find_most_popular_pages(self):
        
        links = self.links

        #{id: pagerank (=[new, old])}の辞書型を作る
        pagerank = {}

        #すべてのpagerankを1.0にする
        for node_id in self.titles:
            pagerank[node_id] = [1.0, 0]
        
        all_node_count = len(pagerank)
        
        delta = 1
        while(delta > 0.01):

            to_all_nodes = 0

            for node_id in pagerank:
                pagerank[node_id][1] = pagerank[node_id][0]
                pagerank[node_id][0] = 0

            for node_id in pagerank:
                next_count = len(links[node_id])
                if next_count != 0:
                    to_next_nodes = pagerank[node_id][1] * 0.85 / next_count
                    for next_node_id in links[node_id]:
                        pagerank[next_node_id][0] += to_next_nodes
                        
                        
                else:
                    # N回のループは、後で一気に回せるようにする。to_all_nodesで、全ノードに振り分けられる分がどれだけあるか足し合わせておく。
                    to_all_nodes += pagerank[node_id][1]

            delta = 0
            for node_id in pagerank:
                # sigma(ai * 0.15 / all_node_count) = sigma(ai) * 0.15 / all_node_count = 1.0 * all_node_count * 0.15 / all_node_count) = 0.15より、
                # 各ノードから全ノードに分配する15%分の合計は、全てのノードに0.15を足すだけでよい。
                # リンクなしのノードからの分配も足す
                pagerank[node_id][0] += 0.15 + to_all_nodes * 0.85 / all_node_count
                delta += (pagerank[node_id][0] - pagerank[node_id][1]) ** 2
        
        answer_id = heapq.nlargest(10, pagerank, key =lambda k : pagerank[k][0])
        answer = [self.titles[page_id] for page_id in answer_id]
        print (answer)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: %s pages_file links_file" % sys.argv[0])
        exit(1)
    
    wikipedia = Wikipedia(sys.argv[1], sys.argv[2])

    # Homework #2
    start = time.time()
    wikipedia.find_most_popular_pages()
    print("Elapsed time: %.3f sec" % (time.time() - start))