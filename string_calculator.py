import re

class StringCalculator:
    def _extract_delimiter(self, input_string):
        if input_string.startswith("//"):
            return input_string[2:input_string.index("\n")], input_string[input_string.index("\n") + 1:]
        return ",", input_string

    def _parse_numbers(self, input_string, delimiter_pattern):
        return [num for num in re.split(delimiter_pattern, input_string) if num]

    def _validate_numbers(self, numbers):
        negatives = [num for num in numbers if num < 0]
        if negatives:
            raise ValueError(f"negative numbers not allowed: {','.join(map(str, negatives))}")

    def add(self, input_string):
        if input_string == "":
            return 0
        delimiter, input_string = self._extract_delimiter(input_string)
        parsed_numbers = self._parse_numbers(input_string, f"{re.escape(delimiter)}|\n")
        numbers = []
        for number in parsed_numbers:
            try:
                numbers.append(int(number))
            except ValueError:
                raise ValueError(f"invalid number: {number}")
        self._validate_numbers(numbers)
        return sum(numbers) if numbers else 0