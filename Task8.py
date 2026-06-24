import json


class Task8:
    def __init__(self, output_task6: str, people_connection, k_length: int):
        """
        Initializes the Task8 class with connection data and a fixed path length.

        :param output_task6: JSON string containing connection data from Task6.
        :param people_connection: JSON file or string containing pairs of people to check connections for.
        :param k_length: Fixed path length to check between people.
        """
        reader_task6 = json.loads(output_task6)
        self.__connections = reader_task6.get("Question 6", {}).get(
            "Pair Matches", []
        )

        if isinstance(people_connection, str):
            reader_pairs = json.loads(people_connection)
        else:
            reader_pairs = json.load(people_connection)

        self.__pairs = reader_pairs.get("keys", [])
        self.k_length = k_length
        self.graph = self.build_graph(self.__connections)

    def build_graph(self, connections):
        """
        Constructs an undirected graph from the connection data.

        :param connections: List of connections between people.
        :return: Dictionary representing the graph where keys are people and values are lists of connected people.
        """
        graph = {}
        for connection in connections:
            name1, name2 = connection
            if isinstance(name1, list):
                name1 = " ".join(name1)
            if isinstance(name2, list):
                name2 = " ".join(name2)

            if name1 not in graph:
                graph[name1] = []
            if name2 not in graph:
                graph[name2] = []
            graph[name1].append(name2)
            graph[name2].append(name1)
        return graph

    def search_path(self, temp, end, k, already_connected):
        """
        Performs a depth-first search to check if a path of exactly `k` length exists between two people.

        :param temp: temp node in the search.
        :param end: Target node to reach.
        :param k: Remaining path length.
        :param already_connected: Set of already_connected nodes.
        :return: Boolean indicating whether a valid path exists.
        """
        if k == 0:
            return temp == end

        already_connected.add(temp)

        for friend in self.graph.get(temp, []):
            if friend not in already_connected:
                if self.search_path(
                    friend, end, k - 1, already_connected.copy()
                ):
                    return True

        return False

    def check_fixed_length_paths(self):
        """
        Determines whether specified pairs of people are connected by an exact path of length `k`.

        :return: List of lists containing pairs of names and a boolean indicating if they are connected at exact `k` length.
        """
        results = []

        for pair in self.__pairs:
            name1, name2 = pair
            name1, name2 = " ".join(name1.split()), " ".join(name2.split())
            is_connected = self.search_path(
                name1, name2, self.k_length, set()
            )
            result = sorted([name1, name2])
            result.append(is_connected)
            results.append(result)

        return results
