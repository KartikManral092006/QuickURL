ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
BASE = len(ALPHABET)


def encode(num: int) -> str:
    if num < 0:
        raise ValueError("Number must be non-negative")
    if num == 0:
        return ALPHABET[0]

    chars: list[str] = []
    while num > 0:
        num, rem = divmod(num, BASE)
        chars.append(ALPHABET[rem])
    return "".join(reversed(chars))


def decode(code: str) -> int:
    if not code:
        raise ValueError("Code cannot be empty")

    value = 0
    for char in code:
        idx = ALPHABET.find(char)
        if idx == -1:
            raise ValueError(f"Invalid base62 character: {char}")
        value = value * BASE + idx
    return value
