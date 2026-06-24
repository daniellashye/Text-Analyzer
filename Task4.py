import json


class Task4:
    def __init__(self, output_task1: str, kseq: str):
        """
        Initializes the Task4 class with processed sentences and key sequences.

        :param output_task1: JSON string containing processed sentence data from Task1.
        :param kseq: JSON file containing key sequences to search for.
        """
        reader = json.loads(output_task1)
        self.__sentences = reader.get("Question 1", {}).get(
            "Processed Sentences", []
        )
        reader_k = json.load(kseq)
        self.__kseq = reader_k.get("keys", {})
        self.__kseq_words = {}

    def create_kseq_words(self):
        """
        Maps sequences to sentences in which they appear.

        :return: Dictionary mapping sequences (as strings) to lists of sentences containing them.
        """
        for seq in self.__kseq:
            str_seq = " ".join(seq)
            if str_seq in self.__kseq_words:
                continue
            duplicate_sentences = set()
            for sentence in self.__sentences:
                for i in range(len(sentence) - len(seq) + 1):
                    if sentence[i : i + len(seq)] == seq:
                        duplicate_sentences.add(tuple(sentence))
            if duplicate_sentences:
                self.__kseq_words[str_seq] = sorted(list(duplicate_sentences))
        final_dict = {
            key: self.__kseq_words[key] for key in sorted(self.__kseq_words)
        }
        return final_dict
