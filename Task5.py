import json
from itertools import chain
import project_helper as helper


class Task5:
    def __init__(self, output_task1: str, n: int):
        """
        Initializes the Task5 class with processed sentences and names from Task1.

        :param output_task1: JSON string containing processed sentence data from Task1.
        :param n: Maximum sequence length to extract.
        """
        reader = json.loads(output_task1)
        self.__sentences = reader.get("Question 1", {}).get(
            "Processed Sentences", []
        )
        lst_names = reader.get("Question 1", {}).get("Processed Names", [])
        self.__dict_names = helper.change_format(lst_names)
        self.__max_n = n
        self.__final_dict_seq = {}

    def get_k_sequences(self, k: int, lst_words: list[str]):
        """
        Extracts all k-length sequences from a given list of words.

        :param k: Length of sequences to extract.
        :param lst_words: List of words from which sequences are extracted.
        :return: List of k-length sequences.
        """
        return [
            " ".join(lst_words[i : i + k])
            for i in range(len(lst_words) - k + 1)
        ]

    def seq_sentence(self, n, lst_sentence: list[str]):
        """
        Extracts all sequences up to length n from a given sentence.

        :param n: Maximum sequence length.
        :param lst_sentence: List of words forming a sentence.
        :return: List of extracted sequences.
        """
        result = []
        for k in range(1, n + 1):
            k_sequences = self.get_k_sequences(k, lst_sentence)
            result.extend(k_sequences)
        return result

    def context_names(self):
        """
        Generates word sequences that provide context for names and their nicknames.

        :return: Dictionary mapping names to sorted lists of contextual sequences.
        """
        for name, nicks in self.__dict_names.items():
            all_names = name.split() + nicks
            sentence_seq = []
            for sentence in self.__sentences:
                in_sentence = False
                for nick in all_names:
                    if type(nick) == str:
                        if nick in sentence:
                            in_sentence = True
                    if in_sentence:
                        sentence_seq.extend(
                            self.seq_sentence(self.__max_n, sentence)
                        )
                        break
                    if type(nick) == list:
                        if all(word in sentence for word in nick):
                            in_sentence = True
                    if in_sentence:
                        sentence_seq.extend(
                            self.seq_sentence(self.__max_n, sentence)
                        )
                        break
                if sentence_seq:
                    words_set = set(sentence_seq)
                    final_seq = list(words_set)
                    self.__final_dict_seq[name] = sorted(final_seq)

        for name, not_split_sentence in self.__final_dict_seq.items():
            result = self.split_sentences(not_split_sentence)
            self.__final_dict_seq[name] = result
        return dict(sorted(self.__final_dict_seq.items()))

    def split_sentences(self, all_sentence: list[str]):
        """
        Splits each phrase into a list of words.

        :param all_sentence: List of phrase strings.
        :return: List of lists of words.
        """
        sublists = []
        for phrase in all_sentence:
            words = phrase.split()
            sublists.append(words)
        return sublists
