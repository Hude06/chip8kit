# chip8kit

The pieces of a CHIP-8 emulator in pure Python: disassembler, assembler, ALU, sprite drawing and an interpreter that runs real programs. Every function has an exact spec and tests; the interpreter is checked instruction by instruction on small programs.

CHIP-8 is a 1970s virtual machine with 35 instructions, 16 registers and a 64x32 screen. Specs follow Cowgod's reference (http://devernay.free.fr/hacks/chip8/C8TECH10.HTM) with the modern shift and load/store behaviour; each module's docstring is the exact contract. `run` may reuse `alu`, `draw_sprite` and `bcd`.

## Functions

| Module | Signature |
|---|---|
| `disassemble` | `disassemble(opcode: int) -> str` |
| `assemble` | `assemble(line: str) -> int` |
| `alu` | `alu(n: int, vx: int, vy: int) -> tuple[int, int | None]` |
| `draw_sprite` | `draw_sprite(screen: list[str], x: int, y: int, sprite: bytes) -> tuple[list[str], bool]` |
| `bcd` | `bcd(value: int) -> tuple[int, int, int]` |
| `run` | `run(program: bytes, steps: int) -> dict` |

Each `chip8kit/<name>.py` holds one stub; its exact behaviour is in the module docstring and `tests/test_<name>.py`.

## Checks

```
python3 scripts/checks/run_tests.py              # everything; unimplemented functions SKIP
python3 scripts/checks/run_tests.py --only NAME  # one function; must fully pass
```

Pure Python 3.11+, standard library only. `tests/` and `scripts/checks/` are protected.

This project is worked on by agents through a Swarm Board.
