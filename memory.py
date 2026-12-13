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
