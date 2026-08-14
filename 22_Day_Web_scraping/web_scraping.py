"""
Day 22: Python Web Scraping
30 Days of Python Course
"""

import json
import re
import requests
from bs4 import BeautifulSoup

# Global User-Agent header to mimic browser requests
HEADERS = {
    'User-Agent': (
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
        'AppleWebKit/537.36 (KHTML, like Gecko) '
        'Chrome/115.0.0.0 Safari/537.36'
    )
}

# EXERCISE 1: Boston University Facts & Stats
def scrape_bu_facts(output_file='bu_facts.json'):
    """Scrapes facts and stats from Boston University website and saves as JSON."""
    url = 'http://www.bu.edu/president/boston-university-facts-stats/'
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')

        facts_data = {
            'title': soup.title.get_text(strip=True) if soup.title else 'BU Facts & Stats',
            'stats': []
        }

        # Targets fact cards, list items, or metric blocks commonly found on BU stats page
        stat_blocks = soup.find_all(['div', 'section'], class_=re.compile(r'(fact|stat|value|metric)', re.I))
        
        if not stat_blocks:
            # Fallback extraction to collect main paragraph/list summaries
            stat_blocks = soup.find_all(['p', 'li'])

        for block in stat_blocks:
            text = block.get_text(strip=True)
            if text and len(text) > 5 and text not in facts_data['stats']:
                facts_data['stats'].append(text)

        # Save to JSON file
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(facts_data, f, indent=4, ensure_ascii=False)

        print(f"Successfully scraped BU Facts and saved to '{output_file}' ({len(facts_data['stats'])} entries found).")
        return facts_data
    except Exception as e:
        print(f"Error scraping BU Facts: {e}")
        return None


# EXERCISE 2: UCI Machine Learning Datasets

def scrape_uci_datasets(output_file='uci_datasets.json'):
    """Scrapes dataset table information from UCI Repository and exports to JSON."""
    url = 'https://archive.ics.uci.edu/ml/datasets.php'
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')

        datasets = []
        # Target the main contents table with cellpadding="3"
        tables = soup.find_all('table', {'cellpadding': '3'})

        if len(tables) > 0:
            target_table = tables[0]
            rows = target_table.find_all('tr')

            # Iterate over data rows (skip header row)
            for row in rows[1:]:
                cols = row.find_all('td')
                if len(cols) >= 7:
                    dataset_info = {
                        'Name': cols[0].get_text(strip=True),
                        'Data_Types': cols[1].get_text(strip=True),
                        'Default_Task': cols[2].get_text(strip=True),
                        'Attribute_Types': cols[3].get_text(strip=True),
                        'Num_Instances': cols[4].get_text(strip=True),
                        'Num_Attributes': cols[5].get_text(strip=True),
                        'Year': cols[6].get_text(strip=True)
                    }
                    if dataset_info['Name']:
                        datasets.append(dataset_info)

        # Export collected data to JSON
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(datasets, f, indent=4, ensure_ascii=False)

        print(f"Successfully scraped UCI Datasets table and saved to '{output_file}' ({len(datasets)} datasets).")
        return datasets
    except Exception as e:
        print(f"Error scraping UCI Datasets: {e}")
        return []


# EXERCISE 3: Wikipedia List of US Presidents

def scrape_us_presidents(output_file='us_presidents.json'):
    """Scrapes Wikipedia US Presidents table and exports parsed data to JSON."""
    url = 'https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States'
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')

        presidents = []
        # Find wikitable containing president listings
        table = soup.find('table', class_=re.compile(r'wikitable', re.I))

        if table:
            rows = table.find_all('tr')
            for row in rows[1:]:
                cols = row.find_all(['th', 'td'])
                
                # Check for table structure containing president details
                if len(cols) >= 4:
                    # Clean up footnote references like [1], [a], etc.
                    clean_text = lambda cell: re.sub(r'\[.*?\]', '', cell.get_text(strip=True))
                    
                    num = clean_text(cols[0])
                    name = clean_text(cols[2]) if len(cols) > 2 else ""
                    term = clean_text(cols[3]) if len(cols) > 3 else ""
                    party = clean_text(cols[5]) if len(cols) > 5 else ""

                    if num and name:
                        presidents.append({
                            'Number': num,
                            'President': name,
                            'Term': term,
                            'Party': party
                        })

        # Save to JSON
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(presidents, f, indent=4, ensure_ascii=False)

        print(f"Successfully scraped US Presidents table and saved to '{output_file}' ({len(presidents)} entries).")
        return presidents
    except Exception as e:
        print(f"Error scraping Wikipedia Presidents: {e}")
        return []
