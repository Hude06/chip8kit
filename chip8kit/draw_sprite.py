"""draw_sprite(screen: list[str], x: int, y: int, sprite: bytes) -> tuple[list[str], bool]

XOR a sprite onto the 64x32 screen, as Dxyn does. Return (new screen, collision).

screen is 32 strings of 64 characters, '#' for a lit pixel and '.' for a dark one; don't modify it, return a new list. Sprite byte r is drawn on row y + r; its most significant bit is column x. The start position wraps (x % 64, y % 32), but the sprite itself is clipped at the right and bottom edges, not wrapped. collision is True if any lit pixel was turned off.
"""


def draw_sprite(*args, **kwargs):
    # TODO(swarm task): implement draw_sprite. Signature: draw_sprite(screen: list[str], x: int, y: int, sprite: bytes) -> tuple[list[str], bool]
    raise NotImplementedError("draw_sprite is not implemented yet")
