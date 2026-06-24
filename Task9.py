from collections import defaultdict, deque
import json


class Task9:
    def __init__(self, task_1_output: str, threshold: int):
        """
        Initializes the Task9 class with processed sentences and a threshold for grouping.

        :param task_1_output: JSON string containing processed sentence data from Task1.
        :param threshold: Minimum number of shared words required to link two sentences.
        """
        reader = json.loads(task_1_output)
        sentences = reader.get("Question 1", {}).get("Processed Sentences", [])
        self.__sentence = sentences
        self.__threshold = threshold

    def build_graph(self, sentences: list[list[str]], T: int):
        """
        Constructs a graph where sentences are nodes, and edges exist between sentences sharing at least `T` words.

        :param sentences: List of tokenized sentences.
        :param T: Minimum number of shared words required to form a connection.
        :return: Dictionary representing the graph, where keys are sentence indices and values are sets of connected indices.
        """
        graph = defaultdict(set)
        num_sentences = len(sentences)

        for i in range(num_sentences):
            for j in range(i + 1, num_sentences):
                common_words = set(sentences[i]) & set(sentences[j])
                if len(common_words) >= T:
                    graph[i].add(j)
                    graph[j].add(i)

        return graph

    def find_groups(self, graph: dict[str:str], num_sentences: int):
        """
        Identifies connected groups of sentences using BFS.

        :param graph: Dictionary representing the sentence connection graph.
        :param num_sentences: Total number of sentences.
        :return: List of groups, where each group contains indices of connected sentences.
        """
        already_connected = set()
        groups = []

        for i in range(num_sentences):
            if i not in already_connected:
                queue = deque([i])
                group = []

                while queue:
                    node = queue.popleft()
                    if node not in already_connected:
                        already_connected.add(node)
                        group.append(node)
                        queue.extend(graph[node])

                groups.append(group)

        return groups

    def group_sentences(self):
        """
        Groups sentences based on shared words and returns them sorted.

        :return: Dictionary mapping group numbers to lists of grouped sentences.
        """
        graph = self.build_graph(self.__sentence, self.__threshold)
        groups = self.find_groups(graph, len(self.__sentence))
        grouped_sentences = [
            sorted([self.__sentence[i] for i in group]) for group in groups
        ]
        grouped_sentences.sort(key=lambda group: (len(group), group))
        result = {
            f"Group {i+1}": group for i, group in enumerate(grouped_sentences)
        }

        return result
