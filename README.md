# LeetCode Solutions in Python

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Solutions](https://img.shields.io/badge/Solutions-233-blue)
![Platform](https://img.shields.io/badge/Platform-LeetCode-FFA116?logo=leetcode&logoColor=white)

A collection of Python solutions to LeetCode problems, organized for quick reference during interview preparation and algorithm practice.

## Highlights

- **233 solution files** covering early LeetCode problems through newer contest problems
- Straightforward implementations with LeetCode-compatible `Solution` classes
- Practice areas include arrays, strings, dynamic programming, graphs, trees, linked lists, greedy algorithms, and mathematics
- Files are named with their LeetCode problem number and title for fast lookup

## Repository Layout

```text
LeetCode_Solutions_Python-main/
├── 1. Two Sum.py
├── 2. Add Two Numbers.py
├── ...
└── README.md
```

Each solution is kept in a standalone Python file named in the format:

```text
<LeetCode problem number>. <Problem title>.py
```

For example, [`1. Two Sum.py`](./1.%20Two%20Sum.py) contains the solution for LeetCode problem 1.

## Solution Topics

| Topic | Example solutions |
| --- | --- |
| Arrays and Hash Tables | [Two Sum](./1.%20Two%20Sum.py), [3Sum](./15.%203Sum.py), [Maximum Number of Balloons](./1189.%20Maximum%20Number%20of%20Balloons.py) |
| Strings | [Longest Palindromic Substring](./5.%20Longest%20Palindromic%20Substring.py), [Valid Parentheses](./20.%20Valid%20Parentheses.py), [Reverse Substrings Between Each Pair of Parentheses](./1190.%20Reverse%20Substrings%20Between%20Each%20Pair%20of%20Parentheses.py) |
| Linked Lists | [Add Two Numbers](./2.%20Add%20Two%20Numbers.py), [Merge Two Sorted Lists](./21.%20Merge%20Two%20Sorted%20Lists.py), [Delete the Middle Node of a Linked List](./2095.%20Delete%20the%20Middle%20Node%20of%20a%20Linked%20List.py) |
| Dynamic Programming | [Longest Valid Parentheses](./32.%20Longest%20Valid%20Parentheses.py), [Distinct Subsequences](./115.%20Distinct%20Subsequences.py), [Stone Game II](./1140.%20Stone%20Game%20II.py) |
| Graphs and Grid Traversal | [Sort Items by Groups Respecting Dependencies](./1203.%20Sort%20Items%20by%20Groups%20Respecting%20Dependencies.py), [Number of Closed Islands](./1254.%20Number%20of%20Closed%20Islands.py), [Network Recovery Pathways](./3620.%20Network%20Recovery%20Pathways.py) |
| Greedy Algorithms | [Container With Most Water](./11.%20Container%20With%20Most%20Water.py), [Minimum Add to Make Parentheses Valid](./921.%20Minimum%20Add%20to%20Make%20Parentheses%20Valid.py), [Maximum Ice Cream Bars](./1833.%20Maximum%20Ice%20Cream%20Bars.py) |
| Mathematics and Number Theory | [Ugly Number III](./1201.%20Ugly%20Number%20III.py), [Greatest Common Divisor of Array](./1979.%20Find%20Greatest%20Common%20Divisor%20of%20Array.py), [GCD of Odd and Even Sums](./3658.%20GCD%20of%20Odd%20and%20Even%20Sums.py) |
| Trees and Binary Search | [Create Binary Tree From Descriptions](./2196.%20Create%20Binary%20Tree%20From%20Descriptions.py), [Count Nodes Equal to Average of Subtree](./2265.%20Count%20Nodes%20Equal%20to%20Average%20of%20Subtree.py) |

## Running a Solution

Most files use the standard LeetCode submission format:

```python
class Solution:
    def methodName(self, ...):
        ...
```

Open a solution file and copy the `Solution` class into a LeetCode editor, or import the file with its Python module name.

Example:

```powershell
python ".\1. Two Sum.py"
```

> The standalone files do not define an executable entry point, so running them without edits usually performs no visible action. Their purpose is to provide copy-ready LeetCode submissions.

## Dependencies

The solutions primarily use Python's standard library. [`1358. Number of Substrings Containing All Three Characters.py`](./1358.%20Number%20of%20Substrings%20Containing%20All%20Three%20Characters.py) additionally requires NumPy:

```powershell
python -m pip install numpy
```

## Finding a Problem

The first number in each filename is the LeetCode problem number. For example:

- `32. Longest Valid Parentheses.py` — problem 32
- `1254. Number of Closed Islands.py` — problem 1254
- `3970. Shortest Path With At Most K Consecutive Identical Characters.py` — problem 3970

You can also search the repository in VS Code with `Ctrl+P` or use:

```powershell
Get-ChildItem -Filter '*Problem Name*.py'
```

## Contributing

Contributions are welcome. When adding a solution:

1. Use the filename format `<number>. <Problem title>.py`.
2. Include a LeetCode-compatible `Solution` class where applicable.
3. Prefer clear variable names and comments only for non-obvious logic.
4. Keep the solution self-contained and avoid unnecessary dependencies.
5. Update the solution count in this README if the repository collection changes.

## License

No license is currently specified for this repository. All rights to original repository content remain with the repository owner unless a license is added.
