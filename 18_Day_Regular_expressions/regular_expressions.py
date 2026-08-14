"""
Day 18: Regular Expressions
30 Days of Python Course
"""

import re
from collections import Counter

# LESSON EXAMPLES & DEMONSTRATIONS

# 1. re.match
txt = 'I love to teach python and javaScript'
match_res = re.match('I love to teach', txt, re.I)
if match_res:
    span = match_res.span()
    start, end = span
    substring = txt[start:end]

# 2. re.search
txt_search = '''Python is the most beautiful language that a human being has ever created.
I recommend python for a first programming language'''
search_res = re.search('first', txt_search, re.I)

# 3. re.findall
all_languages = re.findall('language', txt_search, re.I)
all_pythons = re.findall('[Pp]ython', txt_search)

# 4. re.sub
replaced_txt = re.sub('[Pp]ython', 'JavaScript', txt_search)

noisy_txt = '''%I a%m te%%a%%che%r% a%n%d %% I l%o%ve te%ach%ing.
T%he%re i%s n%o%th%ing as r%ewarding a%s e%duc%at%i%ng a%n%d e%m%p%ow%er%ing p%e%o%ple.
I fo%und te%a%ching m%ore i%n%t%er%%es%ting t%h%an any other %jobs.
D%o%es thi%s m%ot%iv%a%te %y%o%u to b%e a t%e%a%cher?'''
clean_lesson_txt = re.sub('%', '', noisy_txt)


# EXERCISES: LEVEL 1

# 1. Find most frequent words in a paragraph
def most_frequent_words_level1(text):
    # Match words including punctuation-stripped words
    words = re.findall(r'\b\w+\b', text)
    counts = Counter(words)
    # Formatted as (count, word) tuples sorted by frequency descending
    return [(count, word) for word, count in counts.most_common()]


# 2. Extract numbers from text and calculate distance between furthest particles
def distance_between_particles(text):
    # Regex pattern to match negative and positive integers
    pattern = r'-?\d+'
    matches = re.findall(pattern, text)
    numbers = sorted(map(int, matches))
    distance = numbers[-1] - numbers[0]
    return numbers, distance


# EXERCISES: LEVEL 2

# 1. Check if string is a valid Python variable name
def is_valid_variable(name):
    # Regex: Starts with a letter or underscore, followed by zero or more letters, digits, or underscores
    pattern = r'^[a-zA-Z_][a-zA-Z0-9_]*$'
    return bool(re.match(pattern, name))


# EXERCISES: LEVEL 3

# 1. Clean noisy text and find 3 most frequent words
def clean_text(text):
    # Replace all special characters except spaces and standard word chars
    cleaned = re.sub(r'[^a-zA-Z\s]', '', text)
    # Normalize multiple spaces into single space
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    return cleaned


def most_frequent_words(text, top_n=3):
    cleaned = clean_text(text)
    words = cleaned.split()
    counts = Counter(words)
    # Output format matching requirement: list of (count, word) tuples
    return [(count, word) for word, count in counts.most_common(top_n)]
