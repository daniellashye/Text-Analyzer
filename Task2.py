import project_helper as helper
import Task1
import json
import sys


class Task2:
    def __init__(self, task_1_output: str, seq_num: int):
        """
        Initializes the Task2 class with processed sentences and sequence length.

        :param task_1_output: JSON string containing processed sentence data from Task1.
        :param seq_num: Maximum length of sequences to analyze.
        """
        reader = json.loads(task_1_output)
        sentences = reader.get("Question 1", {}).get("Processed Sentences", [])
        self.__sentence_lst = sentences
        self.__seq_num = seq_num

    def count_seq(self):
        """
        Counts the occurrences of sequences of varying lengths up to seq_num.

        :return: List of dictionaries containing sequence counts for each length.
        """
        final_lst = []
        for i in range(1, self.__seq_num + 1):
            final_lst.append(self.count_one_seq(i))
        return final_lst

    def count_one_seq(self, k: int):
        """
        Counts occurrences of sequences of a specific length.

        :param k: Length of sequences to analyze.
        :return: Dictionary mapping sequences to their occurrence counts.
        """
        lst_sentences = self.__sentence_lst
        seq_dict = {}
        for sentence in lst_sentences:
            all_seq = self.all_optional_seq(k, sentence)
            for seq in all_seq:
                if seq in seq_dict:
                    seq_dict[seq] += 1
                else:
                    seq_dict[seq] = 1
        return seq_dict

    def all_optional_seq(self, num: int, words: list[str]):
        """
        Extracts all possible sequences of a given length from a sentence.

        :param num: Length of sequences to extract.
        :param words: List of words in a sentence.
        :return: List of sequences.
        """
        final_seq = []
        for i in range(len(words) - num + 1):
            single_seq = " ".join(words[i : i + num])
            final_seq.append(single_seq)
        return final_seq
