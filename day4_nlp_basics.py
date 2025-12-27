# Day 4 – NLP Basics
# Assignment: Tokenization, Stemming, and Lemmatization using NLTK

import nltk

# Download required NLTK resources

nltk.download('punkt_tab')
nltk.download('wordnet')


# Task 1: Sentence Tokenization

from nltk.tokenize import sent_tokenize

text = "Artificial Intelligence is transforming industries. NLP is a key part of AI. Tokenization is the first NLP step."

sentences = sent_tokenize(text)
print("Task 1 - Sentence Tokenization:")
print(sentences)
print()


# Task 2: Word Tokenization

from nltk.tokenize import word_tokenize

words = word_tokenize(text)
print("Task 2 - Word Tokenization:")
print(words)
print()

# Task 3: Stemming using Porter Stemmer

from nltk.stem import PorterStemmer

stemmer = PorterStemmer()
stem_words = ["playing", "played", "plays", "happily", "studies"]

print("Task 3 - Stemming with Porter Stemmer:")
for word in stem_words:
    print(f"Original: {word} | Stem: {stemmer.stem(word)}")
print()


# Task 4: Lemmatization using WordNet Lemmatizer

from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()
lemma_words = ["running", "cars", "better", "children", "feet"]

print("Task 4 - Lemmatization with WordNet:")
for word in lemma_words:
    print(f"Original: {word} | Lemma: {lemmatizer.lemmatize(word)}")
print()


# Task 5: Stemming vs Lemmatization Comparison

comparison_words = ["running", "studies", "better", "cars", "playing"]

print("Task 5 - Stemming vs Lemmatization:")
for word in comparison_words:
    stem = stemmer.stem(word)
    lemma = lemmatizer.lemmatize(word)
    print(f"Word: {word} | Stem: {stem} | Lemma: {lemma}")
print()


# Bonus Task: Lemmatization with POS Tag (Verb)

single_word = "running"
verb_lemma = lemmatizer.lemmatize(single_word, pos='v')

print("Bonus Task - Lemmatization with POS tag:")
print(f"Original word: {single_word} | Verb Lemma: {verb_lemma}")
