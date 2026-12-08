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


def disassemble(*args, **kwargs):
    # TODO(swarm task): implement disassemble. Signature: disassemble(opcode: int) -> str
    raise NotImplementedError("disassemble is not implemented yet")
