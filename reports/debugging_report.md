# SEN 304 Software Testing and Quality Assurance

# Debugging Report

## Project Title

Transaction Processing System Debugging and Testing


## Student Information

**Name:** Solomon Azowenu  
**Matric No.:** 2024/A/SENG/0146  
**Department:** Software Engineering  
**Email:** solomon.azowenu@miva.edu.ng  

**Course:** SEN 304 - Software Testing and Quality Assurance


# 1. Project Overview

The project implements a simple transaction processing system using Python. 
The system performs transaction validation, fee calculation, balance updates, and receipt generation.

For debugging practice, the program was intentionally developed with different categories of software defects including:

- Runtime errors
- Logical errors
- Syntax errors

The defects were identified using Visual Studio Code debugging tools, including:

- Breakpoints
- Step execution
- Variable inspection

After identifying the defects, corrections were implemented and exception handling was added to improve system reliability.


# 2. Debugging Environment

| Tool | Description |
|---|---|
| Programming Language | Python |
| IDE | Visual Studio Code |
| Debugger | Python Debugger Extension |
| Package Manager | UV |
| Testing Framework | PyTest |


# 3. Identified Bugs and Fixes

## Bug 1: Runtime Error - Division by Zero

### Description

The transaction processing function contained a runtime error caused by dividing the transaction fee by zero.

### Original Code

```python
fee = calculate_fee(amount) / 0
````

### Error Observed

```bash
ZeroDivisionError: division by zero
```

### Identification Method

The issue was discovered by:

* Running the application.
* Setting a breakpoint before fee calculation.
* Stepping through the execution flow.

### Fix Applied

The incorrect calculation was replaced with:

```python
fee = calculate_fee(amount)
```

### Result

The application successfully calculated transaction balances without crashing.

---

## Bug 2: Incorrect Transaction Fee Calculation

### Description

The program returned an incorrect fee for small transactions.

### Original Logic

```python
if amount < 10000:
    return 100
```

The expected fee was ₦50.

### Identification Method

The issue was identified through manual testing and expected result comparison.

### Fix Applied

Changed to:

```python
if amount < 10000:
    return 50
```

### Result

The fee calculation now matches the required specification.

---

## Bug 3: Invalid Amount Validation

### Description

The validation function accepted zero-value transactions.

### Original Code

```python
if amount < 0:
```

### Problem

A transaction amount of ₦0 should not be accepted.

### Fix Applied

Updated validation condition:

```python
if amount <= 0:
```

### Result

The system correctly rejects zero and negative transactions.

---

## Bug 4: Missing Exception Handling

### Description

The program did not properly handle unexpected runtime failures.

#### Improvement Applied

Added exception handling:

```python
try:
    result = process_transfer(balance, amount)

except ValueError as error:
    print(error)

except Exception as error:
    print(error)
```

### Result

The program now fails safely and provides meaningful error messages.

---

## 4. Debugging Process Screenshots

## Screenshot 1: Runtime Error

Shows the initial execution failure caused by division by zero.

File:

```
screenshots/debugging/runtime_error.png
```

---

## Screenshot 2: Breakpoint Variable Inspection

Shows variables inspected during debugging.

File:

```
screenshots/debugging/breakpoint_variable.png
```

---

## Screenshot 3: Bug Location

Shows the exact line causing the runtime failure.

File:

```
screenshots/debugging/bug_location.png
```

---

## Screenshot 4: Successful Execution

Shows the corrected program running successfully.

File:

```
screenshots/debugging/successful_execution.png
```

---

# 5. Conclusion

The debugging process demonstrated how software defects can be identified and resolved using debugging tools.

The use of breakpoints, step execution, and variable inspection helped locate errors efficiently. Exception handling was also introduced to improve application stability and reliability.


