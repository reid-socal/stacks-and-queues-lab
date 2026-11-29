def is_valid_parentheses(s: str) -> bool:
    """
    Return True if the string contains valid, balanced parentheses.
    Only (), {}, and [] are considered valid.

    Approach: scan left to right with a stack (LIFO).
      - Push every opening bracket.
      - On a closing bracket, the most recent unmatched opener (top of the
        stack) must be its partner; otherwise the string is invalid.
      - At the end, the stack must be empty (no unclosed openers).
    Characters that are not brackets are ignored.
    """
    pairs = {")": "(", "]": "[", "}": "{"}  # closing -> matching opening
    stack = []

    for char in s:
        if char in pairs.values():          # opening bracket
            stack.append(char)
        elif char in pairs:                 # closing bracket
            if not stack or stack.pop() != pairs[char]:
                return False                # nothing to match, or wrong type

    return len(stack) == 0                  # leftover openers mean invalid


if __name__ == "__main__":
    for sample in ["()", "{[()]}", "([]{})", "(", "([)]", "(()"]:
        print(f"{sample!r:10} -> {is_valid_parentheses(sample)}")