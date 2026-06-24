import json
import project_helper as helper
from collections import defaultdict
from itertools import combinations


class Task6:
    def __init__(self, output_task1: str, k: int, t: int):
        """
        Initializes the Task6 class with processed sentences, window size, and threshold.

        :param output_task1: JSON string containing processed sentence data from Task1.
        :param k: Window size for determining co-occurrences.
        :param t: Minimum threshold for valid connections.
        """
        reader = json.loads(output_task1)
        self.__sentences = reader.get("Question 1", {}).get(
            "Processed Sentences", []
        )
        lst_names = reader.get("Question 1", {}).get("Processed Names", [])
        self.__dict_names = helper.change_format(lst_names)
        self.__k_window = k
        self.__threshold = t

    def find_direct_connections(self):
        """
        Identifies direct connections between people based on their mentions in overlapping windows of sentences.
        :return: List of tuples representing the connected people pairs.
        """
        name_variants = {}
        for full_name, nicknames in self.__dict_names.items():
            base_name = tuple(full_name.split())
            name_variants[base_name] = base_name
            for nickname_list in nicknames:
                if nickname_list:
                    name_variants[tuple(nickname_list)] = base_name

        connection_counts = defaultdict(int)

        for i in range(len(self.__sentences) - self.__k_window + 1):
            window = [
                word
                for sentence in self.__sentences[i : i + self.__k_window]
                for word in sentence
            ]
            unique_names_in_window = set()

            for name_variant, canonical_name in name_variants.items():
                if any(word in window for word in name_variant):
                    unique_names_in_window.add(canonical_name)

            for name1, name2 in combinations(
                sorted(unique_names_in_window), 2
            ):
                connection_counts[(name1, name2)] += 1

        valid_connections = sorted(
            [
                list(map(list, pair))
                for pair, count in connection_counts.items()
                if count >= self.__threshold
            ]
        )
        return valid_connections
