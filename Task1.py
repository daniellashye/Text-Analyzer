import csv
import string
import sys
import project_helper as helper
import json


class Task_1:
    def __init__(self, sentence_file: str, people_file: str, remove_file: str):
        """
        Initializes the Task_1 class with file paths for sentences, people, and remove words.

        :param sentence_file: Path to the CSV file containing sentences.
        :param people_file: Path to the CSV file containing people names. Can be None.
        :param remove_file: Path to the CSV file containing words to be removed.
        """
        self.__sentence_file = sentence_file
        self.__people_file = people_file if people_file is not None else None
        self.__remove_file = remove_file
        self.__sentences = []
        self.__remove_words = set()

    def open_sentence_file(self):
        """
        Reads the sentence file and loads sentences into a list.
        Exits program if file is not found.
        """
        try:
            with open(self.__sentence_file, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    self.__sentences.append(row["sentence"])
        except FileNotFoundError:
            print("Invalid input")
            sys.exit()

    def open_people_file(self):
        """
        Reads the people file and loads names into a list.
        Exits program if file is not found.
        """
        try:
            with open(self.__people_file, "r") as file:
                reader = list(csv.DictReader(file))
                self.__people = reader
        except FileNotFoundError:
            print("Invalid input")
            sys.exit()

    def open_remove_file(self):
        """
        Reads the remove words file and loads words into a set for filtering.
        Exits program if file is not found.
        """
        try:
            with open(self.__remove_file, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    self.__remove_words.add(row["words"])
        except FileNotFoundError:
            print("Invalid input")
            sys.exit()

    def load_data(self):
        """
        Calls methods to load sentence, people, and remove words data.
        """
        self.open_sentence_file()
        if self.__people_file != None:
            self.open_people_file()
        self.open_remove_file()

    def convert_to_lowercases(self, text: str):
        """
        Converts the input text to lowercase.
        :param text: The text to be converted.
        :return: Lowercased string.
        """
        return text.lower()

    def remove_punctuation(self, text: str):
        """
        Removes punctuation from text and normalizes spaces.
        :param text: The text to be processed.
        :return: Cleaned text without punctuation.
        """
        result = "".join(
            char if char.isalnum() or char.isspace() else " " for char in text
        )
        return " ".join(result.split())

    def remove_unwanted_words(self, sentence: list[str]):
        """
        Removes predefined unwanted words from the given sentence.
        :param sentence: The sentence to be cleaned.
        :return: Cleaned sentence without unwanted words.
        """
        lst_sentence = sentence.split()
        for word in self.__remove_words:
            while word in lst_sentence:
                lst_sentence.remove(word)
        str_sentence = " ".join(lst_sentence)
        return str_sentence

    def process_sentence(self):
        """
        Processes all loaded sentences by converting them to lowercase, removing punctuation, and filtering unwanted words.
        :return: List of cleaned and tokenized sentences.
        """
        for i in range(len(self.__sentences)):
            self.__sentences[i] = self.convert_to_lowercases(
                self.__sentences[i]
            )
            self.__sentences[i] = self.remove_punctuation(self.__sentences[i])
            self.__sentences[i] = self.remove_unwanted_words(
                self.__sentences[i]
            )
        lst = []
        for i in range(len(self.__sentences)):
            self.__sentences[i] = self.__sentences[i].split()
            if self.__sentences[i]:
                lst.append(self.__sentences[i])
        self.__sentences = lst
        return self.__sentences

    def other_names_column(self, processed_names: dict[str:str]):
        """
        Extracts and structures alternative names from the processed names dictionary.
        :param processed_names: Dictionary of processed names.
        :return: List of grouped alternative names.
        """
        other_names = []
        for person_names, other_names_list in processed_names:
            separated_group = []
            for nickname in other_names_list:
                words = nickname.split()
                if len(words) > 1:
                    separated_group.append(words)
                else:
                    separated_group.append(nickname)
            other_names.append(separated_group)
        return other_names

    def remove_from_names(self, processed_list: list[list[str]]):
        """
        Filters out unwanted words from names and their alternative versions.
        :param processed_list: List of first names and their alternative names.
        :return: Cleaned name list.
        """
        updated_processed_list = []
        for first_name_parts, other_names_parts in processed_list:
            filtered_first_name = [
                word
                for word in first_name_parts
                if word not in self.__remove_words
            ]
            filtered_other_names = [
                [
                    word
                    for word in name_parts
                    if word not in self.__remove_words
                ]
                for name_parts in other_names_parts
            ]
            updated_processed_list.append(
                [filtered_first_name, filtered_other_names]
            )
        return updated_processed_list

    def process_names(self):
        """
        Processes names by cleaning and normalizing them, including their alternative names.
        :return: List of processed names and their respective cleaned alternative names.
        """
        names = self.__people
        processed_list = []
        for person in names:
            first_name = self.remove_punctuation(
                self.convert_to_lowercases(person["Name"])
            )
            other_names = person["Other Names"].split(",")
            other_names_list = [
                self.remove_punctuation(
                    self.convert_to_lowercases(name.strip())
                ).split()
                for name in other_names
                if name.strip()
            ]
            processed_list.append([first_name.split(), other_names_list])

        final = self.remove_from_names(processed_list)
        return final

    def get_task1(self):
        """
        Loads and processes the necessary data and returns cleaned sentences and, if available, processed names.
        :return: Tuple containing processed sentences and optionally a dictionary of processed names.
        """
        self.load_data()
        if self.__people_file != None:
            names_dict = helper.change_format(self.process_names())
            return (self.process_sentence(), names_dict)
        else:
            return self.process_sentence(), None
