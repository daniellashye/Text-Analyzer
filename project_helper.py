import csv
import sys
import json
import sys


def change_format(
    people_lst: list[list[list[str]]],
) -> dict[str, list[list[str]]]:
    """
    Converts a nested list of names and nicknames into a dictionary format.

    :param people_lst: List of lists where each entry contains a main name and associated nicknames.
    :return: Dictionary where keys are main names and values are lists of nicknames.
    """
    final_dict = {}

    for person in people_lst:
        name = " ".join(person[0]).strip()
        nick_names = person[1]

        if name and name not in final_dict:
            final_dict[name] = nick_names

    return final_dict


def check_valid_input(num: int):
    """
    Validates whether the given input is a positive integer.

    :param num: The number to validate.
    :return: True if valid, False otherwise.
    """
    if isinstance(num, int) and num > 0:
        return True
    else:
        return False


def check_valid_file(file_path):
    """
    Validates whether the given file exists.

    :param file_name: The name of the file to check.
    :return: True if the file exists, exits the program otherwise.
    """
    try:
        with open(file_path, 'r') as f:
            json.load(f)
            return True
    except FileNotFoundError:
        print("Invalid input")
        sys.exit()


def check_valid_json(json_string):
    """
    Validates whether the given string is a properly formatted JSON.

    :param json_string: A string containing JSON data.
    :return: True if the string contains valid JSON, exits the program otherwise.
    """
    try:
        json.loads(json_string)  # Attempt to parse the JSON string
        return True
    except json.JSONDecodeError as e:
        print("Invalid input: The provided string is not a valid JSON")
        sys.exit()
