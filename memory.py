class Memory:
    def __init__(self):
        self.cells = [0] * 256
        self.changed = set()

    def read(self, addr):
        return self.cells[addr & 0xFF]

    def write(self, addr, value, track_change=True):
        addr &= 0xFF
        val = value & 0xFF
        self.cells[addr] = val
        if track_change:
            self.changed.add(addr)

    def load_byte_initial(self, addr, value):
        self.cells[addr & 0xFF] = value & 0xFF

def is_valid_hex(text):
    if not text:
        return False
    return all(ch in "0123456789ABCDEFabcdef" for ch in text)


def parse_program_file(filepath, memory):
    errors = []
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except OSError as exc:
        return [f"Line 0: cannot open file '{filepath}' ({exc})"]

    for line_no, raw_line in enumerate(lines, start=1):
        no_comment = raw_line.split(";", 1)[0].strip()
        if not no_comment:
            continue

        if ":" not in no_comment:
            errors.append(f"Line {line_no}: missing ':' in '{no_comment}'")
            continue

        addr_part, val_part = [p.strip() for p in no_comment.split(":", 1)]
        if len(addr_part) != 2 or not is_valid_hex(addr_part):
            errors.append(f"Line {line_no}: invalid address in '{no_comment}'")
            continue

        if len(val_part) not in (2, 4) or not is_valid_hex(val_part):
            errors.append(f"Line {line_no}: invalid hex value '{no_comment}'")
            continue

        addr = int(addr_part, 16)
        if len(val_part) == 2:
            if addr > 0xFF:
                errors.append(f"Line {line_no}: address out of range '{no_comment}'")
                continue
            memory.load_byte_initial(addr, int(val_part, 16))
        else:
            if addr > 0xFE:
                errors.append(f"Line {line_no}: instruction out of range '{no_comment}'")
                continue
            hi_byte = int(val_part[:2], 16)
            lo_byte = int(val_part[2:], 16)
            memory.load_byte_initial(addr, hi_byte)
            memory.load_byte_initial(addr + 1, lo_byte)

    return errors


