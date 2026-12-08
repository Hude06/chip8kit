"""assemble(line: str) -> int

Turn one line of CHIP-8 assembly into its 16-bit opcode: the inverse of disassemble, so assemble(disassemble(op)) == op for every op.

Accept any case and any spacing around operands; operands are separated by commas. Numbers may be hex (0x1F) or decimal (31). Accept every form disassemble writes (see chip8kit/disassemble.py), including DW.

Raise ValueError for an empty line, an unknown mnemonic, the wrong number or kind of operands, a register other than V0-VF, or a number too big for its field (kk > 0xFF, nnn > 0xFFF, n > 0xF, DW > 0xFFFF).
"""


def assemble(*args, **kwargs):
    # TODO(swarm task): implement assemble. Signature: assemble(line: str) -> int
    raise NotImplementedError("assemble is not implemented yet")
