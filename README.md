# Multiplicative Persistence Calculator

A simple, efficient Python function to calculate the **multiplicative persistence** of any given integer.

---

## 📋 Description

**Multiplicative persistence** is the number of times you must multiply the digits of a number together before you reach a single-digit number. 

For example, if you pass the number **39** into the function, it takes **3 steps** to reach a single digit:
1. `3 * 9` = **27** (Step 1)
2. `2 * 7` = **14** (Step 2)
3. `1 * 4` = **4**  (Step 3 - Single digit reached!)

Therefore, the multiplicative persistence of 39 is **3**.

---

## 🚀 How It Works

The script breaks down the number into a string to easily iterate through each digit. It uses a `while` loop that continues running as long as the length of the number is greater than 1 digit, tracking the total number of multiplication steps in a `count` variable.

---

## 🛠️ Usage

To use this function in your own Python projects, place `persistence.py` in your project folder and import it:

```python
from persistence import persistence

# Example 1: Test with 39
print(persistence(39))   # Output: 3

# Example 2: Test with 999
print(persistence(999))  # Output: 4

# Example 3: Single digits always return 0
print(persistence(4))    # Output: 0