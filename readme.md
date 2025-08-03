# String Calculator TDD Kata

A Python implementation of the Incubyte String Calculator TDD Kata, following TDD and SOLID principles.

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Run tests: `pytest test_string_calculator.py -v`

## TDD Process
- Tests are written before implementation (Red-Green-Refactor cycle).
- Each test corresponds to a kata requirement (empty string, single number, etc.).
- Frequent commits show the evolution of the solution.

## Design Decisions
- **SOLID Principles**:
  - **SRP**: Logic is split into methods for parsing delimiters, validating numbers, and summing.
  - **OCP**: Extensible for new delimiter types via regex-based parsing.
  - **DIP**: Dependencies are injectable for testing (though simplified in a single file).
- **Variable Names**: Descriptive names like `input_string`, `parsed_numbers`, `delimiter_pattern`.
- Handles edge cases (empty numbers, invalid input) with clear exceptions.
