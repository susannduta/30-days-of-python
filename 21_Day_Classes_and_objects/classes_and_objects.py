"""
Day 21: Classes and Objects
30 Days of Python Course
"""

import math
from collections import Counter


# LESSON EXAMPLES & DEMONSTRATIONS

class Person:
    """Base class representing a person."""
    def __init__(self, firstname='Asabeneh', lastname='Yetayeh', age=250, country='Finland', city='Helsinki'):
        self.firstname = firstname
        self.lastname = lastname
        self.age = age
        self.country = country
        self.city = city
        self.skills = []

    def person_info(self):
        return f'{self.firstname} {self.lastname} is {self.age} years old. He lives in {self.city}, {self.country}.'

    def add_skill(self, skill):
        self.skills.append(skill)


class Student(Person):
    """Inherited class with overridden person_info method."""
    def __init__(self, firstname='Asabeneh', lastname='Yetayeh', age=250, country='Finland', city='Helsinki', gender='male'):
        self.gender = gender
        super().__init__(firstname, lastname, age, country, city)

    def person_info(self):
        pronoun = 'He' if self.gender.lower() == 'male' else 'She'
        return f'{self.firstname} {self.lastname} is {self.age} years old. {pronoun} lives in {self.city}, {self.country}.'


# EXERCISES: LEVEL 1

class Statistics:
    """Calculates summary statistics and measures of central tendency and variability."""
    def __init__(self, data):
        self.data = sorted(list(data))

    def count(self):
        return len(self.data)

    def sum(self):
        return sum(self.data)

    def min(self):
        return min(self.data)

    def max(self):
        return max(self.data)

    def range(self):
        return self.max() - self.min()

    def mean(self):
        return round(self.sum() / self.count(), 1) if self.count() else 0

    def median(self):
        n = self.count()
        if n == 0:
            return 0
        mid = n // 2
        if n % 2 == 1:
            return float(self.data[mid])
        else:
            return (self.data[mid - 1] + self.data[mid]) / 2.0

    def mode(self):
        if not self.data:
            return None
        counts = Counter(self.data)
        mode_val, count = counts.most_common(1)[0]
        return {'mode': mode_val, 'count': count}

    def var(self):
        """Calculates sample variance (n-1 degrees of freedom)."""
        n = self.count()
        if n < 2:
            return 0.0
        m = self.mean()
        variance = sum((x - m) ** 2 for x in self.data) / (n - 1)
        return round(variance, 1)

    def std(self):
        return round(math.sqrt(self.var()), 1)

    def percentile(self, p):
        """Calculates p-th percentile value."""
        if not self.data:
            return 0
        k = (len(self.data) - 1) * (p / 100.0)
        f = math.floor(k)
        c = math.ceil(k)
        if f == c:
            return self.data[int(k)]
        d0 = self.data[int(f)] * (c - k)
        d1 = self.data[int(c)] * (k - f)
        return round(d0 + d1, 1)

    def freq_dist(self):
        """Returns percentage frequency distribution sorted descending."""
        n = self.count()
        if n == 0:
            return []
        counts = Counter(self.data)
        freq = [
            (round((count / n) * 100, 1), val)
            for val, count in counts.most_common()
        ]
        return freq

    def describe(self):
        mode_info = self.mode()
        mode_tuple = (mode_info['mode'], mode_info['count']) if mode_info else (0, 0)
        
        output = (
            f"Count: {self.count()}\n"
            f"Sum: {self.sum()}\n"
            f"Min: {self.min()}\n"
            f"Max: {self.max()}\n"
            f"Range: {self.range()}\n"
            f"Mean: {round(self.mean())}\n"
            f"Median: {round(self.median())}\n"
            f"Mode: {mode_tuple}\n"
            f"Variance: {self.var()}\n"
            f"Standard Deviation: {self.std()}\n"
            f"Frequency Distribution: {self.freq_dist()}"
        )
        return output

# EXERCISES: LEVEL 2

class PersonAccount:
    """Manages financial transactions, incomes, expenses, and overall account balance."""
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        # Incomes and expenses represented as sets of (amount, description) tuples
        self.incomes = set()
        self.expenses = set()

    def add_income(self, amount, description):
        self.incomes.add((float(amount), str(description)))

    def add_expense(self, amount, description):
        self.expenses.add((float(amount), str(description)))

    def total_income(self):
        return sum(amount for amount, _ in self.incomes)

    def total_expense(self):
        return sum(amount for amount, _ in self.expenses)

    def account_balance(self):
        return self.total_income() - self.total_expense()

    def account_info(self):
        info = (
            f"=== Account Statement for {self.firstname} {self.lastname} ===\n"
            f"Total Income:  ${self.total_income():,.2f}\n"
            f"Total Expense: ${self.total_expense():,.2f}\n"
            f"Net Balance:   ${self.account_balance():,.2f}\n"
        )
        return info
