"""assemble(line: str) -> int

Turn one line of CHIP-8 assembly into its 16-bit opcode: the inverse of disassemble, so assemble(disassemble(op)) == op for every op.

Accept any case and any spacing around operands; operands are separated by commas. Numbers may be hex (0x1F) or decimal (31). Accept every form disassemble writes (see chip8kit/disassemble.py), including DW.

Raise ValueError for an empty line, an unknown mnemonic, the wrong number or kind of operands, a register other than V0-VF, or a number too big for its field (kk > 0xFF, nnn > 0xFFF, n > 0xF, DW > 0xFFFF).
"""

_HEX_DIGITS = "0123456789ABCDEF"
_SPECIALS = ("I", "DT", "ST", "K", "F", "B", "[I]")
_NILADIC = {"CLS": 0x00E0, "RET": 0x00EE}
_ALU = {"OR": 0x1, "AND": 0x2, "XOR": 0x3, "ADD": 0x4, "SUB": 0x5, "SHR": 0x6, "SUBN": 0x7, "SHL": 0xE}
_ARITY = {
    "CLS": 0,
    "RET": 0,
    "SYS": 1,
    "DW": 1,
    "CALL": 1,
    "SKP": 1,
    "SKNP": 1,
    "SE": 2,
    "SNE": 2,
    "LD": 2,
    "ADD": 2,
    "RND": 2,
    "DRW": 3,
    **{name: 2 for name in _ALU},
}


def _parse_number(text):
    if text[:2].lower() == "0x":
        return int(text[2:], 16)
    return int(text, 10)


def _parse_operand(token):
    text = token.strip()
    if not text:
        raise ValueError("empty operand")
    upper = text.upper()
    if len(upper) == 2 and upper[0] == "V" and upper[1] in _HEX_DIGITS:
        return ("reg", int(upper[1], 16))
    if upper in _SPECIALS:
        return ("name", upper)
    return ("num", _parse_number(text))


def _fits(value, limit, what):
    if not 0 <= value <= limit:
        raise ValueError(f"{what}: {value} does not fit in 0..{limit:#x}")
    return value


def _register(operand, what):
    if operand[0] != "reg":
        raise ValueError(f"{what}: expected a register V0-VF, got {operand!r}")
    return operand[1]


def _number(operand, limit, what):
    if operand[0] != "num":
        raise ValueError(f"{what}: expected a number, got {operand!r}")
    return _fits(operand[1], limit, what)


def _assemble_ld(operands):
    first, second = operands
    if first == ("name", "I"):
        return 0xA000 | _number(second, 0xFFF, "LD I, 0xnnn")
    if first[0] == "reg":
        register = first[1]
        if second[0] == "num":
            return 0x6000 | (register << 8) | _fits(second[1], 0xFF, "LD Vx, 0xkk")
        if second[0] == "reg":
            return 0x8000 | (register << 8) | (second[1] << 4)
        if second == ("name", "DT"):
            return 0xF000 | (register << 8) | 0x07
        if second == ("name", "K"):
            return 0xF000 | (register << 8) | 0x0A
        if second == ("name", "[I]"):
            return 0xF000 | (register << 8) | 0x65
        raise ValueError(f"LD Vx: expected 0xkk, Vy, DT, K or [I], got {second!r}")
    if first in (("name", "DT"), ("name", "ST")):
        suffix = 0x15 if first[1] == "DT" else 0x18
        return 0xF000 | (_register(second, f"LD {first[1]}, Vx") << 8) | suffix
    if first in (("name", "F"), ("name", "B")):
        suffix = 0x29 if first[1] == "F" else 0x33
        return 0xF000 | (_register(second, f"LD {first[1]}, Vx") << 8) | suffix
    if first == ("name", "[I]"):
        return 0xF000 | (_register(second, "LD [I], Vx") << 8) | 0x55
    raise ValueError(f"LD cannot start with {first!r}")


def _assemble_add(operands):
    first, second = operands
    if first == ("name", "I"):
        return 0xF000 | (_register(second, "ADD I, Vx") << 8) | 0x1E
    if first[0] == "reg":
        register = first[1]
        if second[0] == "num":
            return 0x7000 | (register << 8) | _fits(second[1], 0xFF, "ADD Vx, 0xkk")
        if second[0] == "reg":
            return 0x8000 | (register << 8) | (second[1] << 4) | 0x4
    raise ValueError(f"ADD takes Vx with 0xkk or Vy, or I with Vx; got {first!r} and {second!r}")


def assemble(line: str) -> int:
    if not line.strip():
        raise ValueError("empty line")

    words = line.split(None, 1)
    mnemonic = words[0].upper()
    rest = words[1] if len(words) > 1 else ""
    operands = [_parse_operand(word) for word in rest.split(",")] if rest else []

    if mnemonic == "JP":
        if len(operands) not in (1, 2):
            raise ValueError(f"JP takes 1 or 2 operands, got {len(operands)}")
    elif mnemonic not in _ARITY:
        raise ValueError(f"unknown mnemonic {words[0]!r}")
    elif len(operands) != _ARITY[mnemonic]:
        raise ValueError(f"{mnemonic} takes {_ARITY[mnemonic]} operand(s), got {len(operands)}")

    if mnemonic in _NILADIC:
        return _NILADIC[mnemonic]
    if mnemonic == "DW":
        return _number(operands[0], 0xFFFF, mnemonic)
    if mnemonic == "SYS":
        return _number(operands[0], 0xFFF, mnemonic)
    if mnemonic == "CALL":
        return 0x2000 | _number(operands[0], 0xFFF, mnemonic)
    if mnemonic == "JP":
        if len(operands) == 1:
            return 0x1000 | _number(operands[0], 0xFFF, mnemonic)
        if _register(operands[0], mnemonic) != 0:
            raise ValueError(f"{mnemonic}: the register form is JP V0, 0xnnn")
        return 0xB000 | _number(operands[1], 0xFFF, mnemonic)
    if mnemonic == "RND":
        return 0xC000 | (_register(operands[0], mnemonic) << 8) | _number(operands[1], 0xFF, mnemonic)
    if mnemonic == "DRW":
        return (
            0xD000
            | (_register(operands[0], mnemonic) << 8)
            | (_register(operands[1], mnemonic) << 4)
            | _number(operands[2], 0xF, mnemonic)
        )
    if mnemonic == "SKP":
        return 0xE000 | (_register(operands[0], mnemonic) << 8) | 0x9E
    if mnemonic == "SKNP":
        return 0xE000 | (_register(operands[0], mnemonic) << 8) | 0xA1
    if mnemonic in ("SE", "SNE"):
        register = _register(operands[0], mnemonic)
        other = operands[1]
        if other[0] == "num":
            return (0x3000 if mnemonic == "SE" else 0x4000) | (register << 8) | _fits(other[1], 0xFF, mnemonic)
        if other[0] == "reg":
            return (0x5000 if mnemonic == "SE" else 0x9000) | (register << 8) | (other[1] << 4)
        raise ValueError(f"{mnemonic} Vx takes 0xkk or Vy, got {other[1]!r}")
    if mnemonic == "LD":
        return _assemble_ld(operands)
    if mnemonic == "ADD":
        return _assemble_add(operands)
    if mnemonic in _ALU:
        return (
            0x8000
            | (_register(operands[0], mnemonic) << 8)
            | (_register(operands[1], mnemonic) << 4)
            | _ALU[mnemonic]
        )
    raise ValueError(f"unknown mnemonic {words[0]!r}")