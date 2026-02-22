import numpy as np
import random
import json


class color:
   PURPLE = '\033[95m'
   CYAN = '\033[96m'
   DARKCYAN = '\033[36m'
   BLUE = '\033[94m'
   GREEN = '\033[92m'
   YELLOW = '\033[93m'
   RED = '\033[91m'
   BOLD = '\033[1m'
   UNDERLINE = '\033[4m'
   END = '\033[0m'


with open("dictionary.json", "r") as f:
    words = json.load(f)


VOWELS = "aeiouy"
DIPTHONG = "ĭ"
CONSONANTS = "bcdfghjklmnpqrstvwx"


def make_word(accents=True, size=6):
    length = round(np.random.normal(loc=size))
    length = max(length, 2)
    vowel_start = random.random() < 0.4
    word = ""
    
    syllables = vowel_start + length // 2
    ends_with_vowel = (vowel_start + length - 1) % 2
    stress = random.randint(0, syllables - 1)
    if (stress == syllables - 1 and not ends_with_vowel) or \
        (stress == syllables - 2 and ends_with_vowel) or not accents:
            stress = -1

    i = 0
    syllable = 0
    while i < length:
        if (i + vowel_start) % 2:
            dipthong = random.random() < 0.1
            if dipthong:
                word += DIPTHONG
            word += random.choice(VOWELS)
            if syllable == stress:
                word += u'\u0301'
            syllable += 1
        else:
            word += random.choice(CONSONANTS)
        i += 1
    
    return word


def make_verb(size=6):
    stem = make_word(accents=False, size=size)
    ending_type = stem[-1] in CONSONANTS
    ending = "ĭó" if ending_type else "wó"
    return stem + ending


CONJUGATIONS = [
    ("vó", "ý"), ("voq", "yq"),
    ("vĭý", "ĭó"), ("vĭyq", "ĭoq"),
    ("vĭó", "ĭá"), ("vĭoq", "ĭaq"),
]
def conjugate_verb(verb, person, formal):
    return verb[:-2] + CONJUGATIONS[(person - 1) * 2 + formal][verb[-2] != "w"]


def dump():
    with open("dictionary.json",  "w") as f:
        json.dump(words, f)


def cli():
    word = input("Enter word: ").lower().strip()
    if word in words["translations"]:
        word = words["translations"][word]
    if word in words["definitions"]:
        data = words["definitions"][word]
        print()
        print(color.BOLD + word + " (" + data["type"] + ")" + color.END)
        print("English: '" + data["translation"] + "'")
        print()
        print("Definition: '" + data["definition"] + "'")
        print()
    else:
        word_type = input("Enter word type (n/v/a): ")
        word_definition = input("Enter definition: ")
        word_size = input("Preferred size: ")
        if word_size:
            word_size = int(word_size)
        else:
            word_size = 6
        new_word = make_verb(size=word_size) if word_type == "v" else make_word(size=word_size)
        words["translations"][word] = new_word
        words["definitions"][new_word] = {
            "translation": word,
            "type": word_type,
            "definition": word_definition
        }
        dump()
        


while True:
    cli()
