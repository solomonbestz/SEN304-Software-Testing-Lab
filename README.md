# SEN 304 Software Testing and Quality Assurance Lab

## Student Information

**Name:** Solomon Azowenu

**Matric No.:** 2024/A/SENG/0146

**Department:** Software Engineering

**Email:** solomon.azowenu@miva.edu.ng

---

# Project Overview

This project was developed for the SEN 304 Software Testing and Quality Assurance Tutor-Marked Assessment.

The project demonstrates:

- Software debugging
- Exception handling
- Unit testing using PyTest
- Black-box testing techniques
- White-box testing techniques
- Test coverage analysis

A simple transaction processing system was developed, intentionally debugged, and thoroughly tested.

---

# Project Structure

```text
SEN304-Software-Testing-Lab
│
├── reports
│   ├── debugging_report.md
│   └── testing_summary_report.md
│
├── screenshots
│   ├── debugging
│   └── pytest
│
├── src
│   ├── main.py
│   └── transaction_system.py
│
├── tests
│   └── test_transaction_system.py
│
├── pyproject.toml
├── uv.lock
└── README.md
```

---

# Features

- Transaction amount validation
- Transaction fee calculation
- Money transfer processing
- Receipt generation
- Exception handling
- Automated unit testing

---

# Technologies Used

- Python 3.14
- UV
- PyTest
- PyTest-Cov
- Visual Studio Code

---

# Installation

Clone the repository.

```bash
git clone https://github.com/solomonbestz/SEN304-Software-Testing-Lab.git
```

Move into the project directory.

```bash
cd SEN304-Software-Testing-Lab
```

Install dependencies.

```bash
uv sync
```

---

# Running the Application

```bash
uv run python src/main.py
```

---

# Running Unit Tests

```bash
uv run pytest
```

---

# Running Test Coverage

```bash
uv run pytest --cov=src --cov-report=term-missing
```

---

# Debugging

The debugging exercise demonstrates:

- Breakpoints
- Variable inspection
- Step execution
- Runtime error debugging
- Logical error correction
- Exception handling

Screenshots are available in the `screenshots/debugging` directory.

---

# Testing

The project demonstrates:

## Black-box Testing

- Equivalence Partitioning
- Boundary Value Analysis

## White-box Testing

- Statement Coverage
- Branch Coverage
- Path Coverage

Testing screenshots are available in the `screenshots/pytest` directory.

---

# Reports

The following reports are included:

- Debugging Report
- Testing Summary Report

---

# Author

**Solomon Azowenu**

Software Engineering Department

Miva Open University