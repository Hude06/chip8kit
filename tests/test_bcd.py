"""Tests for chip8kit.bcd (protected: changes need the rules-change approvals)."""
CASES = [
    ([0], (0, 0, 0)),
    ([7], (0, 0, 7)),
    ([42], (0, 4, 2)),
    ([100], (1, 0, 0)),
    ([234], (2, 3, 4)),
    ([255], (2, 5, 5)),
    ([256], 'ValueError'),
    ([-1], 'ValueError'),
]
