# SEN 304 Software Testing and Quality Assurance

# Testing Summary Report

---

## Student Information

**Name:** Solomon Azowenu

**Matric No.:** 2024/A/SENG/0146

**Department:** Software Engineering

**Email:** solomon.azowenu@miva.edu.ng

**Course:** SEN 304 - Software Testing and Quality Assurance

---

# Project Overview

This project implements a simple transaction processing system in Python. The application validates transaction amounts, calculates transaction fees, processes transfers, and generates transaction receipts.

The project demonstrates software testing concepts through unit testing using PyTest and debugging techniques using Visual Studio Code.

---

# Testing Approach

The project was tested using the PyTest framework. Test cases were designed to verify the correctness of individual functions while ensuring both normal and abnormal conditions were considered.

Testing focused on:

- Black-box testing techniques
- White-box testing techniques
- Exception handling
- Edge cases
- Functional correctness

---

# Black-box Testing

The following black-box testing techniques were applied:

## Equivalence Partitioning

Inputs were divided into valid and invalid partitions.

Examples:

- Negative transaction amount
- Zero transaction amount
- Valid transaction amount

Only one representative value from each partition was tested.

---

## Boundary Value Analysis

Boundary values surrounding transaction fee limits were tested.

Examples:

| Test Value | Expected Fee |
|------------|--------------|
| ₦9,999 | ₦50 |
| ₦10,000 | ₦100 |
| ₦10,001 | ₦100 |
| ₦100,000 | ₦100 |
| ₦100,001 | ₦200 |

These tests ensure that fee calculations remain correct around critical boundaries.

---

# White-box Testing

The following white-box testing objectives were achieved.

## Statement Coverage

All executable statements within the transaction processing module were executed during testing.

---

## Branch Coverage

Tests were designed to execute every decision branch including:

- Valid transaction
- Invalid transaction
- Insufficient balance
- Small transaction fee
- Medium transaction fee
- Large transaction fee

---

## Path Coverage

Multiple execution paths through the application were exercised to ensure correct behaviour under different transaction scenarios.

---

# Exception Handling

The system correctly handles invalid transaction amounts by raising a `ValueError`. Tests verified that exceptions are raised whenever invalid data is supplied.

---

# Test Execution Summary

| Item | Result |
|------|--------|
| Total Test Cases | 14 |
| Passed | 14 |
| Failed | 0 |

All implemented test cases passed successfully.

---

# Challenges Encountered

During development, the following challenges were encountered:

- Runtime errors caused by incorrect calculations.
- Logical errors in fee calculation and validation.
- Import configuration for running tests using PyTest and UV.

These issues were successfully resolved before the final test execution.

---

# Conclusion

The project successfully demonstrates debugging and automated unit testing using Python and PyTest.

The implemented tests verified the correctness of transaction processing logic while ensuring appropriate handling of invalid inputs and boundary conditions. The project achieved complete functional coverage of the transaction processing module.