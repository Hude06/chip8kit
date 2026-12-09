"""disassemble(opcode: int) -> str

Turn one 16-bit CHIP-8 opcode into its assembly text.

Syntax (Cowgod's reference, http://devernay.free.fr/hacks/chip8/C8TECH10.HTM), with x/y one uppercase hex register digit, kk two hex digits, nnn three, n one, all uppercase after 0x:
  00E0 CLS | 00EE RET | 0nnn SYS 0xnnn | 1nnn JP 0xnnn | 2nnn CALL 0xnnn | 3xkk SE Vx, 0xkk | 4xkk SNE Vx, 0xkk
  5xy0 SE Vx, Vy | 6xkk LD Vx, 0xkk | 7xkk ADD Vx, 0xkk | 8xy0 LD Vx, Vy | 8xy1 OR Vx, Vy | 8xy2 AND Vx, Vy
  8xy3 XOR Vx, Vy | 8xy4 ADD Vx, Vy | 8xy5 SUB Vx, Vy | 8xy6 SHR Vx, Vy | 8xy7 SUBN Vx, Vy | 8xyE SHL Vx, Vy
  9xy0 SNE Vx, Vy | Annn LD I, 0xnnn | Bnnn JP V0, 0xnnn | Cxkk RND Vx, 0xkk | Dxyn DRW Vx, Vy, 0xn
  Ex9E SKP Vx | ExA1 SKNP Vx | Fx07 LD Vx, DT | Fx0A LD Vx, K | Fx15 LD DT, Vx | Fx18 LD ST, Vx | Fx1E ADD I, Vx
  Fx29 LD F, Vx | Fx33 LD B, Vx | Fx55 LD [I], Vx | Fx65 LD Vx, [I]
  anything else: DW 0xNNNN (all four digits)

Raise ValueError if opcode is not in 0..0xFFFF.
"""

_OPS_8XY = {
    0x0: "LD",
    0x1: "OR",
    0x2: "AND",
    0x3: "XOR",
    0x4: "ADD",
    0x5: "SUB",
    0x6: "SHR",
    0x7: "SUBN",
    0xE: "SHL",
}

_OPS_F = {
    0x07: "LD V{x:X}, DT",
    0x0A: "LD V{x:X}, K",
    0x15: "LD DT, V{x:X}",
    0x18: "LD ST, V{x:X}",
    0x1E: "ADD I, V{x:X}",
    0x29: "LD F, V{x:X}",
    0x33: "LD B, V{x:X}",
    0x55: "LD [I], V{x:X}",
    0x65: "LD V{x:X}, [I]",
}


def disassemble(opcode: int) -> str:
    if not 0 <= opcode <= 0xFFFF:
        raise ValueError(f"opcode {opcode!r} is not in 0..0xFFFF")

    data = opcode & 0xFF
    addr = opcode & 0xFFF
    x = (opcode >> 8) & 0xF
    y = (opcode >> 4) & 0xF
    top = opcode >> 12
    low = opcode & 0xF

    if top == 0x0:
        if opcode == 0x00E0:
            return "CLS"
        if opcode == 0x00EE:
            return "RET"
        return f"SYS 0x{addr:03X}"
    if top == 0x1:
        return f"JP 0x{addr:03X}"
    if top == 0x2:
        return f"CALL 0x{addr:03X}"
    if top == 0x3:
        return f"SE V{x:X}, 0x{data:02X}"
    if top == 0x4:
        return f"SNE V{x:X}, 0x{data:02X}"
    if top == 0x5:
        if low == 0x0:
            return f"SE V{x:X}, V{y:X}"
    if top == 0x6:
        return f"LD V{x:X}, 0x{data:02X}"
    if top == 0x7:
        return f"ADD V{x:X}, 0x{data:02X}"
    if top == 0x8:
        mnemonic = _OPS_8XY.get(low)
        if mnemonic is not None:
            return f"{mnemonic} V{x:X}, V{y:X}"
    if top == 0x9:
        if low == 0x0:
            return f"SNE V{x:X}, V{y:X}"
    if top == 0xA:
        return f"LD I, 0x{addr:03X}"
    if top == 0xB:
        return f"JP V0, 0x{addr:03X}"
    if top == 0xC:
        return f"RND V{x:X}, 0x{data:02X}"
    if top == 0xD:
        return f"DRW V{x:X}, V{y:X}, 0x{low:X}"
    if top == 0xE:
        if data == 0x9E:
            return f"SKP V{x:X}"
        if data == 0xA1:
            return f"SKNP V{x:X}"
    if top == 0xF:
        template = _OPS_F.get(data)
        if template is not None:
            return template.format(x=x)

    return f"DW 0x{opcode:04X}"