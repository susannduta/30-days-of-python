"""
Day 19: File Handling
30 Days of Python Course
"""

import csv
import json
import os
import re
from collections import Counter

# Standard English stop words list for exercise text processing
STOP_WORDS = {
    'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", "you've",
    "you'll", "you'd", 'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his',
    'himself', 'she', "she's", 'her', 'hers', 'herself', 'it', "it's", 'its', 'itself',
    'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom',
    'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be',
    'been', 'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a',
    'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until', 'while', 'of', 'at',
    'by', 'for', 'with', 'about', 'against', 'between', 'into', 'through', 'during',
    'before', 'after', 'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out', 'on',
    'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when',
    'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other',
    'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very',
    's', 't', 'can', 'will', 'just', 'don', "don't", 'should', "should've", 'now', 'd',
    'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn', "couldn't",
    'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', "hasn't", 'haven',
    "haven't", 'isn', "isn't", 'ma', 'mightn', "mightn't", 'mustn', "mustn't", 'needn',
    "needn't", 'shan', "shan't", 'shouldn', "shouldn't", 'wasn', "wasn't", 'weren',
    "weren't", 'won', "won't", 'wouldn', "wouldn't"
}


# EXERCISES: LEVEL 1

# 1. Count number of lines and words in a file
def count_lines_and_words(filename):
    if not os.path.exists(filename):
        return {"error": f"File '{filename}' not found."}
    
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read()
        lines = text.splitlines()
        words = re.findall(r'\b\w+\b', text)
        return {
            'lines': len(lines),
            'words': len(words)
        }


# 2. Find the n most spoken languages
def most_spoken_languages(filename, top_n=10):
    if not os.path.exists(filename):
        return []
    
    with open(filename, 'r', encoding='utf-8') as f:
        countries = json.load(f)
        
    language_counter = Counter()
    for country in countries:
        for lang in country.get('languages', []):
            language_counter[lang] += 1
            
    # Format required: list of (count, language) tuples
    return [(count, lang) for lang, count in language_counter.most_common(top_n)]


# 3. Find the n most populated countries
def most_populated_countries(filename, top_n=10):
    if not os.path.exists(filename):
        return []
    
    with open(filename, 'r', encoding='utf-8') as f:
        countries = json.load(f)
        
    sorted_countries = sorted(countries, key=lambda x: x.get('population', 0), reverse=True)
    
    return [
        {'country': country['name'], 'population': country['population']}
        for country in sorted_countries[:top_n]
    ]


# EXERCISES: LEVEL 2

# 1. Extract all incoming email addresses from a file
def extract_email_addresses(filename):
    if not os.path.exists(filename):
        return []
    
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read()
        
    # Matches email addresses in header fields like "From: " or raw text
    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
    return list(dict.fromkeys(emails))  # Preserve insertion order while removing duplicates


# 2 & 3. Find most common words in a string or file
def find_most_common_words(source, top_n=10):
    if os.path.isfile(source):
        with open(source, 'r', encoding='utf-8') as f:
            text = f.read().lower()
    else:
        text = str(source).lower()
        
    words = re.findall(r'\b[a-z]+\b', text)
    word_counts = Counter(words)
    return [(count, word) for word, count in word_counts.most_common(top_n)]


# 4. Text similarity evaluator
def clean_text(text):
    # Strip non-alphanumeric characters except whitespace
    cleaned = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return re.sub(r'\s+', ' ', cleaned).lower().strip()


def remove_support_words(text_or_words):
    if isinstance(text_or_words, str):
        words = clean_text(text_or_words).split()
    else:
        words = text_or_words
    return [word for word in words if word not in STOP_WORDS]


def check_text_similarity(source1, source2):
    """Calculates Jaccard similarity coefficient between two texts or files."""
    def get_processed_words(src):
        if os.path.isfile(src):
            with open(src, 'r', encoding='utf-8') as f:
                content = f.read()
        else:
            content = str(src)
        return set(remove_support_words(content))

    set1 = get_processed_words(source1)
    set2 = get_processed_words(source2)

    if not set1 or not set2:
        return 0.0

    intersection = set1.intersection(set2)
    union = set1.union(set2)
    return round(len(intersection) / len(union), 4)


# 5. Find 10 most repeated words in Romeo and Juliet (excluding stop words)
def most_repeated_words_romeo(filename='./data/romeo_and_juliet.txt', top_n=10):
    if not os.path.exists(filename):
        return []
    
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read()
        
    filtered_words = remove_support_words(text)
    counts = Counter(filtered_words)
    return [(count, word) for word, count in counts.most_common(top_n)]


# 6. Hacker News CSV analysis
def analyze_hacker_news(filename='./data/hacker_news.csv'):
    if not os.path.exists(filename):
        return {"error": f"File '{filename}' not found."}
        
    python_count = 0
    javascript_count = 0
    java_not_js_count = 0
    
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader, None)  # Skip CSV header
        
        for row in reader:
            line_text = " ".join(row)
            
            # 1) Lines containing python or Python
            if re.search(r'python', line_text, re.I):
                python_count += 1
                
            # 2) Lines containing JavaScript, javascript or Javascript
            if re.search(r'javascript', line_text, re.I):
                javascript_count += 1
                
            # 3) Lines containing Java and NOT JavaScript
            has_java = re.search(r'\bJava\b', line_text)
            has_js = re.search(r'javascript', line_text, re.I)
            if has_java and not has_js:
                java_not_js_count += 1

    return {
        'python_lines': python_count,
        'javascript_lines': javascript_count,
        'java_not_js_lines': java_not_js_count
    }

