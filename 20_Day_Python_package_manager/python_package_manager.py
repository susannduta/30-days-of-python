"""
Day 20: Python PIP - Python Package Manager
30 Days of Python Course
"""

import re
import statistics
from collections import Counter
import requests
from bs4 import BeautifulSoup

# EXERCISE 1: Most Frequent Words in Romeo & Juliet

def get_top_words_from_url(url, top_n=10):
    """Fetches text from a URL and returns top N most frequent words."""
    try:
        response = requests.get(url)
        response.raise_for_status()
        text = response.text.lower()
        
        # Filter for standard words (excluding numbers and punctuation)
        words = re.findall(r'\b[a-z]+\b', text)
        
        # Simple stop words filter for cleaner result
        stop_words = {'the', 'and', 'to', 'of', 'i', 'a', 'in', 'is', 'that', 'my', 'you', 'it', 'with'}
        filtered_words = [w for w in words if w not in stop_words]
        
        counts = Counter(filtered_words)
        return counts.most_common(top_n)
    except Exception as e:
        return f"Error fetching URL: {e}"

# EXERCISE 2: Cat API Analysis

def parse_range(range_str):
    """Helper to parse range strings like '3 - 5' into min/max numbers."""
    parts = [float(x.strip()) for x in range_str.split('-') if x.strip().isdigit() or '.' in x.strip()]
    if len(parts) == 2:
        return parts[0], parts[1]
    elif len(parts) == 1:
        return parts[0], parts[0]
    return 0.0, 0.0


def analyze_cats_api():
    """Calculates statistics for weight and life span, and creates country frequency table."""
    url = 'https://api.thecatapi.com/v1/breeds'
    try:
        response = requests.get(url)
        response.raise_for_status()
        breeds = response.json()
        
        weights = []
        lifespans = []
        country_breed_freq = {}

        for breed in breeds:
            # 1. Metric weight
            if 'weight' in breed and 'metric' in breed['weight']:
                min_w, max_w = parse_range(breed['weight']['metric'])
                weights.extend([min_w, max_w])

            # 2. Lifespan
            if 'life_span' in breed:
                min_l, max_l = parse_range(breed['life_span'])
                lifespans.extend([min_l, max_l])

            # 3. Country of origin frequency
            origin = breed.get('origin', 'Unknown')
            country_breed_freq[origin] = country_breed_freq.get(origin, 0) + 1

        def calc_stats(data_list):
            return {
                'min': min(data_list),
                'max': max(data_list),
                'mean': round(statistics.mean(data_list), 2),
                'median': round(statistics.median(data_list), 2),
                'std_dev': round(statistics.stdev(data_list), 2)
            }

        return {
            'weight_stats_kg': calc_stats(weights),
            'lifespan_stats_years': calc_stats(lifespans),
            'country_frequency': country_breed_freq
        }
    except Exception as e:
        return f"Error analyzing Cat API: {e}"

# EXERCISE 3: Countries API Analysis

def analyze_countries_api():
    """Finds top 10 largest countries, top 10 languages, and total unique languages."""
    # Using modern, reliable alternative endpoint
    url = 'https://restcountries.com/v2/all'
    try:
        response = requests.get(url)
        response.raise_for_status()
        countries = response.json()

        # 1. 10 Largest Countries by Area
        sorted_by_area = sorted(
            [c for c in countries if 'area' in c],
            key=lambda x: x['area'],
            reverse=True
        )
        top_10_largest = [
            {'country': c['name'], 'area': c['area']} for c in sorted_by_area[:10]
        ]

        # 2 & 3. Most spoken languages & total number of languages
        languages_counter = Counter()
        all_languages = set()

        for c in countries:
            for lang_obj in c.get('languages', []):
                lang_name = lang_obj.get('name')
                if lang_name:
                    languages_counter[lang_name] += 1
                    all_languages.add(lang_name)

        return {
            'top_10_largest_countries': top_10_largest,
            'top_10_spoken_languages': languages_counter.most_common(10),
            'total_languages_count': len(all_languages)
        }
    except Exception as e:
        return f"Error analyzing Countries API: {e}"

# EXERCISE 4: Web Scraping UCI Datasets
def scrape_uci_datasets():
    """Scrapes dataset titles/content from UCI ML Repository using BeautifulSoup."""
    url = 'https://archive.ics.uci.edu/ml/datasets.php'
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Scrape paragraph summaries or dataset names from HTML elements
        dataset_links = soup.find_all('a', href=re.compile(r'datasets/'))
        datasets = list(dict.fromkeys([link.text.strip() for link in dataset_links if link.text.strip()]))
        
        return datasets[:10] if datasets else "Page loaded successfully, but table tags require dynamic parsing."
    except Exception as e:
        return f"Error/Note scraping UCI: {e}"

