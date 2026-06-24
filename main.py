from Task1 import Task_1
from Task2 import Task2
from Task3 import Task3
from Task4 import Task4
from Task5 import Task5
from Task6 import Task6
from Task7 import Task7
from Task8 import Task8
from Task9 import Task9
import convert_to_json as JsonConverter
import project_helper as helper
import sys
import argparse


def create_task_1(sentences_file, names_file, remove_file):
    """
    Executes Task1 and converts the result into JSON format.

    :param sentences_file: Path to the sentence file.
    :param names_file: Path to the names file.
    :param remove_file: Path to the file containing words to remove.
    :return: JSON-formatted output.
    """
    new_task1 = Task_1(sentences_file, names_file, remove_file)
    sentences, people_dict = new_task1.get_task1()
    converter = JsonConverter.from_task1(sentences, people_dict)
    return converter


def create_task_2(output_task1, num):
    """
    Executes Task2 and converts the result into JSON format.

    :param output_task1: JSON-formatted Task1 output.
    :param num: Maximum sequence length.
    :return: JSON-formatted output.
    """
    new_task2 = Task2(output_task1, num)
    final_count = new_task2.count_seq()
    converter = JsonConverter.from_task2(final_count, num)
    return converter


def creat_task_3(output_task1):
    """
    Executes Task3 and converts the result into JSON format.

    :param output_task1: JSON-formatted Task1 output.
    :return: JSON-formatted output.
    """
    new_task3 = Task3(output_task1)
    final_count = new_task3.count_names()
    converter = JsonConverter.from_task3(final_count)
    return converter


def create_task_4(output_task1, k_seq):
    """
    Executes Task4 and converts the result into JSON format.

    :param output_task1: JSON-formatted Task1 output.
    :param k_seq: JSON-formatted sequence query.
    :return: JSON-formatted output.
    """
    new_task4 = Task4(output_task1, k_seq)
    seq_dict = new_task4.create_kseq_words()
    converter = JsonConverter.from_task4(seq_dict)
    return converter


def create_task_5(output_task1, n_max):
    """
    Executes Task5 and converts the result into JSON format.

    :param output_task1: JSON-formatted Task1 output.
    :param n_max: Maximum sequence length.
    :return: JSON-formatted output.
    """
    new_task5 = Task5(output_task1, n_max)
    context_names_dict = new_task5.context_names()
    converter = JsonConverter.from_task5(context_names_dict)
    return converter


def create_task_6(output_task1, k, t):
    """
    Executes Task6 and converts the result into JSON format.

    :param output_task1: JSON-formatted Task1 output.
    :param k: Window size for determining co-occurrences.
    :param t: Minimum threshold for valid connections.
    :return: JSON-formatted output.
    """
    new_task6 = Task6(output_task1, k, t)
    connection_people = new_task6.find_direct_connections()
    converter = JsonConverter.from_task6(connection_people)
    return converter


def create_task7(output_task6, people_con, m):
    """
    Executes Task7 and converts the result into JSON format.

    :param output_task6: JSON-formatted Task6 output.
    :param people_con: JSON-formatted file containing people connection queries.
    :param m: Maximum distance for determining connections.
    :return: JSON-formatted output.
    """
    new_task7 = Task7(output_task6, people_con, m)
    direct_connection = new_task7.are_people_connected()
    converter = JsonConverter.from_task7(direct_connection)
    return converter


def create_task8(output_task6, people_con, k):
    """
    Executes Task8 and converts the result into JSON format.

    :param output_task6: JSON-formatted Task6 output.
    :param people_con: JSON-formatted file containing people connection queries.
    :param k: Fixed length path to check between people.
    :return: JSON-formatted output.
    """
    new_task8 = Task8(output_task6, people_con, k)
    direct_connection = new_task8.check_fixed_length_paths()
    converter = JsonConverter.from_task8(direct_connection)
    return converter


def create_task9(output_task1, threshold):
    """
    Executes Task9 and converts the result into JSON format.

    :param output_task1: JSON-formatted Task1 output.
    :param threshold: Minimum number of shared words required to link two sentences.
    :return: JSON-formatted output.
    """
    new_task9 = Task9(output_task1, threshold)
    group_sentences = new_task9.group_sentences()
    converter = JsonConverter.from_task9(group_sentences)
    return converter


def readargs(args=None):
    parser = argparse.ArgumentParser(
        prog="Text Analyzer project",
    )
    # General arguments
    parser.add_argument("-t", "--task", help="task number", required=True)
    parser.add_argument(
        "-s",
        "--sentences",
        help="Sentence file path",
    )
    parser.add_argument(
        "-n",
        "--names",
        help="Names file path",
    )
    parser.add_argument(
        "-r",
        "--removewords",
        help="Words to remove file path",
    )
    parser.add_argument(
        "-p",
        "--preprocessed",
        help="json with preprocessed data",
    )
    # Task specific arguments
    parser.add_argument(
        "--maxk",
        type=int,
        help="Max k",
    )
    parser.add_argument(
        "--fixed_length",
        type=int,
        help="fixed length to find",
    )
    parser.add_argument(
        "--windowsize",
        type=int,
        help="Window size",
    )
    parser.add_argument(
        "--pairs",
        help="json file with list of pairs",
    )
    parser.add_argument(
        "--threshold",
        type=int,
        help="graph connection threshold",
    )
    parser.add_argument(
        "--maximal_distance",
        type=int,
        help="maximal distance between nodes in graph",
    )

    parser.add_argument(
        "--qsek_query_path",
        help="json file with query path",
    )
    return parser.parse_args(args)


def main():
    args = readargs()

    if args.task == "1":
        print(create_task_1(args.sentences, args.names, args.removewords))

    if args.task == "2":
        if helper.check_valid_input(args.maxk) != True:
            print("Invalid input")
            sys.exit()
        else:
            if args.preprocessed == None:
                cleaned_task1 = create_task_1(
                    args.sentences, None, args.removewords
                )
                if helper.check_valid_json(cleaned_task1):
                    print(create_task_2(cleaned_task1, args.maxk))
            else:
                if helper.check_valid_file(args.preprocessed):
                    print(
                        create_task_2(
                            open(args.preprocessed).read(), args.maxk
                        )
                    )

    if args.task == "3":
        if args.preprocessed == None:
            cleaned_task1 = create_task_1(
                args.sentences, args.names, args.removewords
            )
            if helper.check_valid_json(cleaned_task1):
                print(creat_task_3(cleaned_task1))
        else:
            if helper.check_valid_file(args.preprocessed):
                print(creat_task_3(open(args.preprocessed).read()))

    if args.task == "4":
        if args.preprocessed == None:
            cleaned_task1 = create_task_1(
                args.sentences, None, args.removewords
            )
            if helper.check_valid_json(
                cleaned_task1
            ) and helper.check_valid_file(args.qsek_query_path):
                print(create_task_4(cleaned_task1, open(args.qsek_query_path)))
        else:
            if helper.check_valid_file(
                args.preprocessed
            ) and helper.check_valid_file(args.qsek_query_path):
                print(
                    create_task_4(
                        open(args.preprocessed).read(),
                        open(args.qsek_query_path),
                    )
                )

    if args.task == "5":
        if helper.check_valid_input(args.maxk) != True:
            print("Invalid input")
            sys.exit()
        else:
            if args.preprocessed == None:
                cleaned_task1 = create_task_1(
                    args.sentences, args.names, args.removewords
                )
                if helper.check_valid_json(cleaned_task1):
                    print(create_task_5(cleaned_task1, args.maxk))
            else:
                if helper.check_valid_file(args.preprocessed):
                    print(
                        create_task_5(
                            open(args.preprocessed).read(), args.maxk
                        )
                    )

    if args.task == "6":
        if (
            helper.check_valid_input(args.windowsize) != True
            or helper.check_valid_input(args.threshold) != True
        ):
            print("Invalid input")
            sys.exit()
        else:
            if args.preprocessed == None:
                cleaned_task1 = create_task_1(
                    args.sentences, args.names, args.removewords
                )
                print(
                    create_task_6(
                        cleaned_task1, args.windowsize, args.threshold
                    )
                )
            else:
                if helper.check_valid_file(args.preprocessed):
                    print(
                        create_task_6(
                            open(args.preprocessed).read(),
                            args.windowsize,
                            args.threshold,
                        )
                    )

    if args.task == "7":
        if (
            helper.check_valid_input(args.windowsize) != True
            or helper.check_valid_input(args.threshold) != True
            or helper.check_valid_input(args.maximal_distance) != True
        ):
            print("Invalid input")
            sys.exit()
        else:
            if args.preprocessed == None:
                cleaned_task1 = create_task_1(
                    args.sentences, args.names, args.removewords
                )
                connection_people = create_task_6(
                    cleaned_task1, args.windowsize, args.threshold
                )
                if helper.check_valid_file(args.pairs):
                    print(
                        create_task7(
                            connection_people,
                            open(args.pairs),
                            args.maximal_distance,
                        )
                    )
            else:
                if helper.check_valid_file(
                    args.preprocessed
                ) and helper.check_valid_file(args.pairs):
                    print(
                        create_task7(
                            open(args.preprocessed).read(),
                            open(args.pairs),
                            args.maximal_distance,
                        )
                    )

    if args.task == "8":
        if (
            helper.check_valid_input(args.windowsize) != True
            or helper.check_valid_input(args.threshold) != True
            or helper.check_valid_input(args.fixed_length) != True
        ):
            print("Invalid input")
            sys.exit()
        else:
            if args.preprocessed == None:
                cleaned_task1 = create_task_1(
                    args.sentences, args.names, args.removewords
                )
                connection_people = create_task_6(
                    cleaned_task1, args.windowsize, args.threshold
                )
                if helper.check_valid_file(args.pairs):
                    print(
                        create_task8(
                            connection_people,
                            open(args.pairs),
                            args.fixed_length,
                        )
                    )

            else:
                if helper.check_valid_file(
                    args.preprocessed
                ) and helper.check_valid_file(args.pairs):
                    print(
                        create_task8(
                            open(args.preprocessed).read(),
                            open(args.pairs),
                            args.fixed_length,
                        )
                    )

    if args.task == "9":
        if helper.check_valid_input(args.threshold) != True:
            print("Invalid input")
            sys.exit()
        else:
            if args.preprocessed == None:
                cleaned_task1 = create_task_1(
                    args.sentences, None, args.removewords
                )
                print(create_task9(cleaned_task1, args.threshold))
            else:
                if helper.check_valid_file(args.preprocessed):
                    print(
                        create_task9(
                            open(args.preprocessed).read(), args.threshold
                        )
                    )


if __name__ == "__main__":

    main()
