MAX_STEPS = 1000

def to_signed8(val: int) -> int:
  val&= 0xFF
  return val - 256 if val >= 0x80 else val

class CPU
def __init__(self, memory, start_pc: int = 0x00):
  self.memory = memory
  self.registers = [0] * 16
  self.pc = start_pc & =xFF
  self.ir = 0x0000
  self.steps = 0
  self.halted = False
  self:stop_reason = ""
  self.trace = []
