import json
import project_helper as helper


class Task3:
    def __init__(self, task1_output: str):
        """
        Initializes the Task3 class with processed sentences and names from Task1.

        :param task1_output: JSON string containing processed sentence data from Task1.
        """
        reader = json.loads(task1_output)
        self.__sentences = reader.get("Question 1", {}).get(
            "Processed Sentences", []
        )
        lst_names = reader.get("Question 1", {}).get("Processed Names", [])
        self.__dict_names = helper.change_format(lst_names)

    def count_names(self):
        """
        Counts occurrences of names and their nicknames in sentences.

        :return: Dictionary mapping names to their occurrence counts.
        """
        name_count_dict = {}
        for full_name, nicknames in self.__dict_names.items():
            count_total = 0
            full_name_parts = full_name.split()
            for part in full_name_parts:
                count_total += sum(
                    self.count_one_word(part, sentence)
                    for sentence in self.__sentences
                )
            for nickname in nicknames:
                count_total += sum(
                    1
                    for sentence in self.__sentences
                    if self.is_nickname_in_sentence(nickname, sentence)
                )
            if count_total > 0:
                name_count_dict[full_name] = count_total
        sorted_dict = {
            key: name_count_dict[key] for key in sorted(name_count_dict)
        }
        return sorted_dict

    def count_one_word(self, word: str, sentence: list[str]):
        """
        Counts occurrences of a specific word in a sentence.

        :param word: The word to count.
        :param sentence: The list of words forming a sentence.
        :return: Number of occurrences of the word in the sentence.
        """
        return sum(1 for w in sentence if w == word)

    def is_nickname_in_sentence(
        self, nickname_list: list[str], sentence: list[str]
    ):
        """
        Checks if a nickname appears in a sentence.

        :param nickname_list: List of possible nickname variations.
        :param sentence: List of words forming a sentence.
        :return: True if the nickname is found in the sentence, False otherwise.
        """
        return self.check_nicknames(nickname_list, sentence)

    def check_nicknames(
        self, nick_name_lst: list[str], sentence_lst: list[str]
    ):
        """
        Checks if a sequence of words (nickname) appears in a given sentence.

        :param sublist: List of words forming a nickname.
        :param mainlist: List of words forming a sentence.
        :return: True if the nickname appears in the sentence, False otherwise.
        """
        len_nick = len(nick_name_lst)
        len_sentence = len(sentence_lst)
        for i in range(len_sentence - len_nick + 1):
            if sentence_lst[i : i + len_nick] == nick_name_lst:
                return True
        return False
