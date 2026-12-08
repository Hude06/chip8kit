"""run(program: bytes, steps: int) -> dict

Run a CHIP-8 program for exactly `steps` instructions and return its state: {'v': [V0..VF], 'i': I, 'pc': PC, 'stack': [return addresses, oldest first], 'screen': 32 strings as in draw_sprite}.

Memory is 4096 bytes, all zero except the font at 0x050 (80 bytes, 5 per hex digit 0-F, bytes F0 90 90 90 F0 | 20 60 20 20 70 | F0 10 F0 80 F0 | F0 10 F0 10 F0 | 90 90 F0 10 10 | F0 80 F0 10 F0 | F0 80 F0 90 F0 | F0 10 20 40 40 | F0 90 F0 90 F0 | F0 90 F0 10 F0 | F0 90 F0 90 90 | E0 90 E0 90 E0 | F0 80 80 80 F0 | E0 90 90 90 E0 | F0 80 F0 80 F0 | F0 80 F0 80 80) and the program, loaded at 0x200. PC starts at 0x200; V, I, the stack, both timers and the screen start at zero/dark.

Every instruction advances PC by 2 first; skips add another 2, jumps and calls set PC (Bnnn: nnn + V0), CALL pushes the address after itself. 8xyn follows chip8kit.alu (when x is F, the flag wins). Dxyn draws the n bytes at I with chip8kit.draw_sprite's rules and sets VF to 1 on collision, else 0. Fx1E: I = (I + Vx) & 0xFFF. Fx29: I = 0x50 + 5 * (Vx & 0xF). Fx33 writes bcd(Vx) to I, I+1, I+2. Fx55 / Fx65 store / load V0..Vx at I..I+x and leave I unchanged. Fx15 / Fx18 set the timers and Fx07 reads the delay timer; timers do not count down inside run. 0nnn other than 00E0/00EE is unsupported.

Raise ValueError on an unsupported opcode (0nnn, Cxkk, Ex9E, ExA1, Fx0A and every DW), RET with an empty stack, a 17th nested CALL, a read or write past 0xFFF, a PC past 0xFFE, or a program longer than 3584 bytes.
"""


def run(*args, **kwargs):
    # TODO(swarm task): implement run. Signature: run(program: bytes, steps: int) -> dict
    raise NotImplementedError("run is not implemented yet")
