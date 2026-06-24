import json
import project_helper as helper
from collections import deque


class Task7:
    def __init__(self, output_task6: str, people_connection: str, max_dis):
        """
        Initializes the Task7 class with connection data and a distance threshold.

        :param output_task6: JSON string containing connection data from Task6.
        :param people_connection: JSON file containing pairs of people to check connections for.
        :param max_dis: Maximum allowable distance for two people to be considered connected.
        """
        reader = json.loads(output_task6)
        self.__connections = reader.get("Question 6", {}).get(
            "Pair Matches", []
        )
        reader_k = json.load(people_connection)
        self.__pairs = reader_k.get("keys", {})
        self.__max_d = max_dis

    def build_graph(self):
        """
        Constructs an undirected graph from the connection data.

        :return: Dictionary representing the graph where keys are people and values are sets of connected people.
        """
        graph = {}
        for person1, person2 in self.__connections:
            p1, p2 = tuple(person1), tuple(person2)
            if p1 not in graph:
                graph[p1] = set()
            if p2 not in graph:
                graph[p2] = set()
            graph[p1].add(p2)
            graph[p2].add(p1)
        return graph

    def are_people_connected(self):
        """
        Determines whether specified pairs of people are connected within the maximum allowed distance.

        :return: List of lists containing pairs of names and a boolean indicating if they are connected.
        """
        graph = self.build_graph()

        def bfs(start, end):
            """
            Performs a breadth-first search to determine if two people are connected within max distance.

            :param start: Starting person.
            :param end: Target person.
            :return: Boolean indicating whether the two people are connected within the maximum distance.
            """
            if start == end:
                return True

            visited = set()
            queue = deque([(start, 0)])

            while queue:
                current, distance = queue.popleft()
                if current in visited:
                    continue
                visited.add(current)

                if distance >= self.__max_d:
                    continue

                for neighbor in graph.get(current, []):
                    if neighbor == end:
                        return True
                    queue.append((neighbor, distance + 1))

            return False

        results = []
        for name1, name2 in sorted(
            self.__pairs, key=lambda x: sorted((x[0], x[1]))
        ):

            connected = bfs(tuple(name1.split()), tuple(name2.split()))
            results.append(sorted([name1, name2]) + [connected])

        return results
