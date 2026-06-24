from typing import TypeAlias, List, Dict
import json

Sentence: TypeAlias = str


def from_task1(
    cleaned_sentences: List[List[Sentence]],
    processed_names: Dict[Sentence, List[Sentence]] = None,
):
    """
    Converts cleaned sentences and processed names from Task1 into JSON format.

    :param cleaned_sentences: List of tokenized and processed sentences.
    :param processed_names: Dictionary mapping names to their variations, optional.
    :return: JSON string.
    """
    if processed_names != None:
        processed_n = cleaned_to_json_format(processed_names)
        output = {
            f"Question {1}": {
                "Processed Sentences": cleaned_sentences,
                "Processed Names": processed_n,
            }
        }
        return json.dumps(output, indent=4)
    else:
        output = {
            f"Question {1}": {
                "Processed Sentences": cleaned_sentences,
            }
        }
        return json.dumps(output, indent=4)


def cleaned_to_json_format(
    processed_names: Dict[Sentence, List[Sentence]],
) -> List:
    """
    Converts processed names dictionary into a structured JSON-compatible format.

    :param processed_names: Dictionary mapping names to variations.
    :return: List of formatted names.
    """
    final_lst_names = []
    for name in processed_names.keys():
        final_lst_names.append([name.split(), processed_names[name]])
    return final_lst_names


def from_task2(lst_sentences: List[Dict[str, int]], num: int):
    """
    Converts sequence count data from Task2 into JSON format.

    :param lst_sentences: List of dictionaries mapping sequences to their counts.
    :param num: Sequence length.
    :return: JSON string.
    """
    final_dict = {}
    for i in range(len(lst_sentences)):
        final_dict[f"{i+1}_seq"] = lst_sentences[i]

    seq_counts_list = []
    for seq, counts in final_dict.items():
        sorted_counts = [[k, v] for k, v in sorted(counts.items())]
        seq_counts_list.append([seq, sorted_counts])
    output = {f"Question {2}": {f"{num}-Seq Counts": seq_counts_list}}
    return json.dumps(output, indent=4)


def from_task3(name_counting: Dict[str, int]):
    """
    Converts name mention counts from Task3 into JSON format.

    :param name_counting: Dictionary mapping names to their counts.
    :return: JSON string.
    """
    formatted_output = {
        "Question 3": {
            "Name Mentions": [
                [name, count] for name, count in name_counting.items()
            ]
        }
    }
    return json.dumps(formatted_output, indent=4, ensure_ascii=False)


def from_task4(seq_dict: Dict[str, str]):
    """
    Converts sequence matches from Task4 into JSON format.

    :param seq_dict: Dictionary mapping sequences to matches.
    :return: JSON string.
    """
    output_data = {"Question 4": {"K-Seq Matches": []}}

    for key, value in seq_dict.items():
        formatted_entry = [key, value]
        output_data["Question 4"]["K-Seq Matches"].append(formatted_entry)

    return json.dumps(output_data, indent=4)


def from_task5(context_names_dict: Dict[str, List[str]]):
    """
    Converts person context and sequence data from Task5 into JSON format.

    :param context_names_dict: Dictionary mapping people to their contextual sequences.
    :return: JSON string.
    """
    json_format = {
        "Question 5": {
            "Person Contexts and K-Seqs": [
                [person, kseqs] for person, kseqs in context_names_dict.items()
            ]
        }
    }
    return json.dumps(json_format, indent=4)


def from_task6(connenction_people: Dict[str, str]):
    """
    Converts connection data from Task6 into JSON format.

    :param connection_people: Dictionary mapping connections.
    :return: JSON string.
    """
    output = {
        "Question 6": {
            "Pair Matches": [list(pair) for pair in connenction_people]
        }
    }
    return json.dumps(output, indent=4)


def from_task7(direct_connection: dict[str, str]):
    """
    Converts direct connection data from Task7 into JSON format.

    :param direct_connection: Dictionary mapping direct connections.
    :return: JSON string.
    """
    output = {"Question 7": {"Pair Matches": direct_connection}}
    return json.dumps(output, indent=4)


def from_task8(exact_connection):
    """
    Converts exact connection data from Task8 into JSON format.

    :param exact_connection: List of exact connection pairs.
    :return: JSON string.
    """
    output = {"Question 8": {"Pair Matches": exact_connection}}
    return json.dumps(output, indent=4)


def from_task9(group_connections: dict[str, str]):
    """
    Converts group connection data from Task9 into JSON format.

    :param group_connections: Dictionary mapping group matches.
    :return: JSON string.
    """
    formatted_output = {
        "Question 9": {
            "group Matches": [
                [group, sentences]
                for group, sentences in group_connections.items()
            ]
        }
    }
    return json.dumps(formatted_output, indent=4)
