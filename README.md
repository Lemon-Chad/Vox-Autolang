# Vox Autolang

I had a brief conlang phase, and the idea of an automated languages enticed me. This project servers as a CLI dictionary for a "Vox" conlang. You can look up words and it will provide a translation.

This is rather simple, but the real appeal is the automatically generated translations. If a word has never been translated, it will ask for a word type (noun, verb, adjective), a definition, and an ideal length for the word (optional). It will then automatically generate a pronouncable word using collections of consonants, vowels, and dipthongs that flow nicely decided via algorithm. Verbs will follow a common suffix scheme depending on the ending, to allow for conjugation according to the language rules (lost to Google Drive). This allows for the language to build itself, while having a centralized dictionary. This ensures every word has a translation without necessarily being defined already.
