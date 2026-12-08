"""alu(n: int, vx: int, vy: int) -> tuple[int, int | None]

The 8xyn arithmetic instructions: return (new Vx, new VF), with VF None when the instruction leaves it unchanged. vx and vy are 0..255.

n   result              VF
0   vy                  unchanged
1   vx | vy             unchanged
2   vx & vy             unchanged
3   vx ^ vy             unchanged
4   (vx + vy) & 0xFF    1 if vx + vy > 255 else 0
5   (vx - vy) & 0xFF    1 if vx >= vy else 0
6   vx >> 1             vx & 1          (shifts Vx; Vy is ignored)
7   (vy - vx) & 0xFF    1 if vy >= vx else 0
E   (vx << 1) & 0xFF    vx >> 7         (shifts Vx; Vy is ignored)

Raise ValueError for any other n.
"""


def alu(*args, **kwargs):
    # TODO(swarm task): implement alu. Signature: alu(n: int, vx: int, vy: int) -> tuple[int, int | None]
    raise NotImplementedError("alu is not implemented yet")
