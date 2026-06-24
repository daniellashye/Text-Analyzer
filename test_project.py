import unittest
from Task1 import Task_1
from Task2 import Task2
from Task3 import Task3
from Task4 import Task4
from Task5 import Task5
from Task6 import Task6
from Task7 import Task7
from Task8 import Task8
from Task9 import Task9
import project_helper as helper
import convert_to_json as JsonConverter
import unittest
import json
import tempfile
import os
import csv
from main import (
    create_task_1,
    create_task_2,
    creat_task_3,
    create_task_4,
    create_task_5,
    create_task_6,
    create_task7,
    create_task8,
    create_task9,
)


class Tests(unittest.TestCase):
    def setUp(self):
        """Creates temporary CSV files for Task1 testing."""
        self.sentences_file = tempfile.NamedTemporaryFile(
            mode="w", delete=False, newline=""
        )
        with open(self.sentences_file.name, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["sentence"])
            writer.writerow(["This is a test sentence."])
            writer.writerow(["Another example with names."])

        self.names_file = tempfile.NamedTemporaryFile(
            mode="w", delete=False, newline=""
        )
        with open(self.names_file.name, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Other Names"])
            writer.writerow(["John Doe", "Johnny, Jonathan"])
            writer.writerow(["Jane Smith", "Janie, Jany"])

        self.remove_words_file = tempfile.NamedTemporaryFile(
            mode="w", delete=False, newline=""
        )
        with open(self.remove_words_file.name, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["words"])
            writer.writerow(["is"])
            writer.writerow(["a"])

    def test_task1(self):
        """Test preprocessing of Task1 with temporary files."""
        task = Task_1(
            self.sentences_file.name,
            self.names_file.name,
            self.remove_words_file.name,
        )
        processed_sentences, processed_names = task.get_task1()
        expected_sentences = [
            ["this", "test", "sentence"],
            ["another", "example", "with", "names"],
        ]
        expected_names = {
            "john doe": [["jonathan"], ["johnny"]],
            "jane smith": [["jany"], ["janie"]],
        }

        self.assertEqual(processed_sentences, expected_sentences)
        for key in processed_names:
            processed_names[key] = sorted(processed_names[key])
        for key in expected_names:
            expected_names[key] = sorted(expected_names[key])
        self.assertEqual(processed_names, expected_names)

    def test_task2(self):
        """Test sequence counting in Task2."""
        task1_output = json.dumps(
            {
                "Question 1": {
                    "Processed Sentences": [
                        ["this", "test", "sentence"],
                        ["another", "example", "with", "names"],
                    ]
                }
            }
        )
        task = Task2(task1_output, 2)
        counts = task.count_seq()
        expected_counts = [
            {
                "this": 1,
                "test": 1,
                "sentence": 1,
                "another": 1,
                "example": 1,
                "with": 1,
                "names": 1,
            },
            {
                "this test": 1,
                "test sentence": 1,
                "another example": 1,
                "example with": 1,
                "with names": 1,
            },
        ]
        self.assertEqual(counts, expected_counts)

    def test_task3(self):
        """Test name counting in Task3."""
        task1_output = json.dumps(
            {
                "Question 1": {
                    "Processed Sentences": [
                        ["john", "doe", "test"],
                        ["this", "is", "johnny"],
                    ],
                    "Processed Names": {
                        "John Doe": [["Johnny"], ["Jonathan"]]
                    },
                }
            }
        )
        task = Task3(task1_output)
        counts = task.count_names()

        expected_counts = {}  # "John Doe" ו-"Johnny" מופיעים במשפטים
        self.assertEqual(counts, expected_counts)

    def test_task4(self):
        """Test K-seq matching in Task4."""
        task1_output = json.dumps(
            {
                "Question 1": {
                    "Processed Sentences": [
                        ["this", "is", "a", "test"],
                        ["another", "test", "sentence"],
                    ]
                }
            }
        )
        kseq_data = json.dumps(
            {"keys": [["test", "sentence"], ["this", "is"]]}
        )
        kseq_file = tempfile.NamedTemporaryFile(mode="w", delete=False)
        kseq_file.write(kseq_data)
        kseq_file.close()
        kseq_json = kseq_file.name
        with open(kseq_json, "r") as f:
            task = Task4(task1_output, f)
        matches = task.create_kseq_words()

        expected_matches = {
            "test sentence": [("another", "test", "sentence")],
            "this is": [("this", "is", "a", "test")],
        }
        self.assertEqual(matches, expected_matches)

    def test_task5(self):
        """Test context extraction in Task5."""
        task1_output = json.dumps(
            {
                "Question 1": {
                    "Processed Sentences": [
                        ["given", "another", "detention"],
                        [
                            "mcgonagall",
                            "mcgonagall",
                            "square",
                            "spectacles",
                            "flashing",
                            "alarmingly",
                        ],
                    ],
                    "Processed Names": [
                        [["malcolm", "mcgonagall"], []],
                    ],
                }
            }
        )
        task = Task5(task1_output, 2)
        contexts = task.context_names()
        expected_contexts = {
            "malcolm mcgonagall": [
                ["alarmingly"],
                ["flashing"],
                ["flashing", "alarmingly"],
                ["mcgonagall"],
                ["mcgonagall", "mcgonagall"],
                ["mcgonagall", "square"],
                ["spectacles"],
                ["spectacles", "flashing"],
                ["square"],
                ["square", "spectacles"],
            ]
        }
        self.assertEqual(contexts, expected_contexts)

    def test_task6(self):
        """Test direct connections in Task6."""
        task1_output = json.dumps(
            {
                "Question 1": {
                    "Processed Sentences": [
                        ["gargoyle", "high", "pitched", "voice"],
                        ["well", "us", "place", "hasn"],
                        ["harry", "knocked"],
                        [
                            "harry",
                            "heard",
                            "footsteps",
                            "door",
                            "opened",
                            "harry",
                            "harry",
                            "face",
                            "face",
                            "professor",
                            "mcgonagall",
                        ],
                    ],
                    "Processed Names": [
                        [["malcolm", "mcgonagall"], []],
                        [
                            ["harry", "potter"],
                            [
                                ["lived"],
                                ["undesirable", "number"],
                                ["chosen"],
                                ["parry", "otter"],
                                ["chosen"],
                                ["mudbloods", "friend"],
                            ],
                        ],
                        [["harvey", "ridgebit"], []],
                        [["hassan", "mostafa"], []],
                    ],
                }
            }
        )
        task = Task6(task1_output, 2, 1)
        connections = task.find_direct_connections()
        expected_connections = [
            [["harry", "potter"], ["malcolm", "mcgonagall"]]
        ]

        self.assertEqual(connections, expected_connections)

    def test_task7(self):
        """Test connection checking with max distance in Task7."""
        task6_output = json.dumps(
            {
                "Question 6": {
                    "Pair Matches": [
                        [["harry"], ["john"]],
                        [["john"], ["jane"]],
                        [["jane"], ["harry"]],
                    ]
                }
            }
        )

        people_pairs = json.dumps(
            {
                "keys": [
                    ["harry", "jane"],
                    ["harry", "john"],
                    ["john", "jane"],
                    ["harry", "dumbledore"],
                ]
            }
        )

        import tempfile

        people_file = tempfile.NamedTemporaryFile(mode="w", delete=False)
        people_file.write(people_pairs)
        people_file.close()

        with open(people_file.name, "r") as f:
            task = Task7(task6_output, f, 2)  # max_distance=2
        connections = task.are_people_connected()

        expected_connections = [
            ["dumbledore", "harry", False],
            ["harry", "jane", True],
            ["harry", "john", True],
            ["jane", "john", True],
        ]
        self.assertEqual(connections, expected_connections)

    def test_task8(self):
        """Test fixed-length path checking in Task8."""
        task6_output = json.dumps(
            {
                "Question 6": {
                    "Pair Matches": [
                        [["harry"], ["john"]],
                        [["john"], ["jane"]],
                        [["jane"], ["harry"]],
                    ]
                }
            }
        )

        people_pairs = json.dumps(
            {
                "keys": [
                    ["harry", "jane"],
                    ["harry", "john"],
                    ["john", "jane"],
                    ["harry", "dumbledore"],
                ]
            }
        )

        import tempfile

        people_file = tempfile.NamedTemporaryFile(mode="w", delete=False)
        people_file.write(people_pairs)
        people_file.close()

        with open(people_file.name, "r") as f:
            task = Task8(task6_output, f, 2)
        connections = task.check_fixed_length_paths()
        expected_connections = [
            ["harry", "jane", True],
            ["harry", "john", True],
            ["john", "jane", True],
            ["harry", "dumbledore", False],
        ]
        self.assertEqual(connections, expected_connections)

    def test_task9(self):
        """Test sentence grouping in Task9."""
        task1_output = json.dumps(
            {
                "Question 1": {
                    "Processed Sentences": [
                        ["harry", "likes", "apple"],
                        ["john", "likes", "apple"],
                        ["john", "plays", "tennis"],
                        ["jane", "plays", "tennis"],
                        ["jane", "loves", "music"],
                        ["harry", "enjoys", "music"],
                    ]
                }
            }
        )

        task = Task9(task1_output, 2)
        groups = task.group_sentences()

        expected_groups = {
            "Group 1": [["harry", "enjoys", "music"]],
            "Group 2": [["jane", "loves", "music"]],
            "Group 3": [
                ["harry", "likes", "apple"],
                ["john", "likes", "apple"],
            ],
            "Group 4": [
                ["jane", "plays", "tennis"],
                ["john", "plays", "tennis"],
            ],
        }

        self.assertEqual(groups, expected_groups)

    def test_convert_to_json(self):
        """Test conversion functions in convert_to_json.py."""
        # Test from_task1
        cleaned_sentences = [
            ["harry", "likes", "apple"],
            ["john", "plays", "tennis"],
        ]
        processed_names = {"harry": ["potter"], "john": ["doe"]}
        json_output = JsonConverter.from_task1(
            cleaned_sentences, processed_names
        )
        parsed_output = json.loads(json_output)
        self.assertIn("Question 1", parsed_output)
        self.assertEqual(
            parsed_output["Question 1"]["Processed Sentences"],
            cleaned_sentences,
        )

        # Test from_task2
        sequence_counts = [
            {"harry": 2, "likes": 1},
            {"harry likes": 1, "likes apple": 1},
        ]
        json_output = JsonConverter.from_task2(sequence_counts, 2)
        parsed_output = json.loads(json_output)
        self.assertIn("Question 2", parsed_output)

        # Test from_task3
        name_counts = {"harry": 3, "john": 2}
        json_output = JsonConverter.from_task3(name_counts)
        parsed_output = json.loads(json_output)
        self.assertIn("Question 3", parsed_output)

        # Test from_task4
        kseq_matches = {"harry likes": "apple", "john plays": "tennis"}
        json_output = JsonConverter.from_task4(kseq_matches)
        parsed_output = json.loads(json_output)
        self.assertIn("Question 4", parsed_output)

        # Test from_task5
        person_contexts = {"harry": [["harry", "likes"], ["likes", "apple"]]}
        json_output = JsonConverter.from_task5(person_contexts)
        parsed_output = json.loads(json_output)
        self.assertIn("Question 5", parsed_output)

        # Test from_task6
        pair_matches = [["harry", "john"], ["john", "jane"]]
        json_output = JsonConverter.from_task6(pair_matches)
        parsed_output = json.loads(json_output)
        self.assertIn("Question 6", parsed_output)

        # Test from_task7
        direct_connections = {"harry_john": True, "john_jane": False}
        json_output = JsonConverter.from_task7(direct_connections)
        parsed_output = json.loads(json_output)
        self.assertIn("Question 7", parsed_output)

        # Test from_task8
        exact_connections = [["harry", "john", True], ["john", "jane", False]]
        json_output = JsonConverter.from_task8(exact_connections)
        parsed_output = json.loads(json_output)
        self.assertIn("Question 8", parsed_output)

        # Test from_task9
        group_matches = {
            "Group 1": [["harry", "likes", "apple"]],
            "Group 2": [["john", "plays", "tennis"]],
        }
        json_output = JsonConverter.from_task9(group_matches)
        parsed_output = json.loads(json_output)
        self.assertIn("Question 9", parsed_output)

    def test_project_helper(self):
        """Test utility functions in project_helper.py."""

        # Test change_format
        people_list = [
            [["attentive", "wizard"], []],
            [["bertram", "aubrey"], []],
            [["audrey", "weasley"], []],
            [["augusta", "gran", "longbottom"], []],
            [["augustus", "pye"], []],
            [["augustus", "rookwood"], []],
            [["augustus", "worme"], []],
            [["auntie", "muriel"], []],
            [["aunt", "marge", "dursley"], []],
            [["aurelius", "dumbledore"], []],
            [["aurora", "sinistra"], []],
            [["avery"], []],
        ]
        formatted = helper.change_format(people_list)

        expected_format = {
            "attentive wizard": [],
            "bertram aubrey": [],
            "audrey weasley": [],
            "augusta gran longbottom": [],
            "augustus pye": [],
            "augustus rookwood": [],
            "augustus worme": [],
            "auntie muriel": [],
            "aunt marge dursley": [],
            "aurelius dumbledore": [],
            "aurora sinistra": [],
            "avery": [],
        }
        self.assertEqual(formatted, expected_format)

        # Test check_valid_input
        self.assertTrue(helper.check_valid_input(5))
        self.assertFalse(helper.check_valid_input(-1))
        self.assertFalse(helper.check_valid_input("string"))

        # Test check_valid_file
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        temp_file.close()
        self.assertTrue(helper.check_valid_file(temp_file.name))
        os.remove(temp_file.name)

    def tearDown(self):
        self.sentences_file.close()
        self.names_file.close()
        self.remove_words_file.close()
        """Deletes temporary files after tests run."""
        os.remove(self.sentences_file.name)
        os.remove(self.names_file.name)
        os.remove(self.remove_words_file.name)


if __name__ == "__main__":
    unittest.main()
