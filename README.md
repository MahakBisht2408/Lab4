# Lab 4: NumPy & Pandas Data Analysis

## Overview

This repository contains solutions, sample test cases, and generated outputs for **Lab 4**, covering core data manipulation and analysis workflows with **NumPy** and **Pandas**:

1. **Q1_FPL19 (`fpl19_numpy_analyzer.py`)**: NumPy array statistics, odd-index slicing (`arr[1::2]`), and vectorized arithmetic (`arr + 5`).
2. **Q2_FPL20 (`fpl20_pandas_filtering.py`)**: Pandas DataFrame filtering (`marks >= 60` and `attendance >= 75`) and multi-key sorting (marks descending, name ascending).
3. **Q3_FPL21 (`fpl21_missing_value_cleaning.py`)**: Missing-value (`NA` -> `NaN`) handling, category-mean imputation, alphabetical group summary, and CSV export (`cleaned_data.csv`).

---

## Repository Structure

```text
Lab4/
├── README.md
├── Q1_FPL19/
│   ├── fpl19_numpy_analyzer.py
│   └── samples.txt
├── Q2_FPL20/
│   ├── fpl20_pandas_filtering.py
│   └── samples.txt
└── Q3_FPL21/
    ├── fpl21_missing_value_cleaning.py
    ├── cleaned_data.csv
    └── samples.txt
```

---

## Setup Instructions

### Prerequisites
- Python 3.9 or higher

### Install Dependencies (`numpy` and `pandas`)

Using `pip`:

```bash
python3 -m pip install numpy pandas
```

Or inside a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy pandas
```

### Running Each Program

Each program reads from standard input (`stdin`). From the `Lab4/` root directory:

```bash
python3 Q1_FPL19/fpl19_numpy_analyzer.py
python3 Q2_FPL20/fpl20_pandas_filtering.py
python3 Q3_FPL21/fpl21_missing_value_cleaning.py
```

---

## Sample Inputs and Outputs

### 1. Q1_FPL19: NumPy Array Analyzer (`Q1_FPL19/fpl19_numpy_analyzer.py`)

#### Sample 1: Standard Positive Integers
**Input:**
```text
6
10 25 30 15 40 5
```
**Output:**
```text
Maximum: 40
Minimum: 5
Mean: 20.83
Odd-Indexed Elements: [25 15  5]
Array + 5: [15 30 35 20 45 10]
```

#### Sample 2: Negative Numbers and Zero
**Input:**
```text
6
-10 0 3 -4 0 2
```
**Output:**
```text
Maximum: 3
Minimum: -10
Mean: -1.50
Odd-Indexed Elements: [ 0 -4  2]
Array + 5: [-5  5  8  1  5  7]
```

#### Sample 3: Minimum Length Boundary (`n = 2`)
**Input:**
```text
2
12 24
```
**Output:**
```text
Maximum: 24
Minimum: 12
Mean: 18.00
Odd-Indexed Elements: [24]
Array + 5: [17 29]
```

---

### 2. Q2_FPL20: Pandas Filtering and Sorting (`Q2_FPL20/fpl20_pandas_filtering.py`)

#### Sample 1: Standard Eligible Students
**Input:**
```text
6
Alice 85 90
Bob 59 95
Charlie 72 75
Diana 60 75
Ethan 92 74
Fiona 78 88
```
**Output:**
```text
Total Eligible Students: 4
   name  marks  attendance
  Alice     85          90
  Fiona     78          88
Charlie     72          75
  Diana     60          75
```

#### Sample 2: No Eligible Students
**Input:**
```text
4
Liam 55 80
Maya 90 60
Noah 59 74
Olivia 40 50
```
**Output:**
```text
No Eligible Students
```

#### Sample 3: Tied Marks with Alphabetical Name Tie-Breaking
**Input:**
```text
6
Zara 85 90
Aaron 85 80
Liam 92 88
Bella 85 95
Karan 70 76
Mia 92 82
```
**Output:**
```text
Total Eligible Students: 6
 name  marks  attendance
 Liam     92          88
  Mia     92          82
Aaron     85          80
Bella     85          95
 Zara     85          90
Karan     70          76
```

---

### 3. Q3_FPL21: Missing-Value Cleaning and Group Summary (`Q3_FPL21/fpl21_missing_value_cleaning.py`)

#### Sample 1: Primary Run with Missing Values (Generates `Q3_FPL21/cleaned_data.csv`)
**Input:**
```text
8
Electronics 120
Books 40
Electronics NA
Clothing 60
Books NA
Electronics 180
Clothing 80
Clothing NA
```
**Output:**
```text
Missing Values Filled: 3
Category Averages:
Books: 40.00
Clothing: 70.00
Electronics: 150.00
```
**Generated `Q3_FPL21/cleaned_data.csv`:**
```csv
category,value
Electronics,120.0
Books,40.0
Electronics,150.0
Clothing,60.0
Books,40.0
Electronics,180.0
Clothing,80.0
Clothing,70.0
```

#### Sample 2: No Missing Values
**Input:**
```text
5
Produce 15
Dairy 30
Produce 25
Bakery 12
Dairy 40
```
**Output:**
```text
Missing Values Filled: 0
Category Averages:
Bakery: 12.00
Dairy: 35.00
Produce: 20.00
```

#### Sample 3: Multiple Missing Values in Same Category & Decimal Values
**Input:**
```text
7
Hardware 55.5
Software NA
Hardware NA
Network 80
Software 120
Hardware 64.5
Software NA
```
**Output:**
```text
Missing Values Filled: 3
Category Averages:
Hardware: 60.00
Network: 80.00
Software: 120.00
```
