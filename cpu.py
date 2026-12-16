from memory import execute_role_a_opcode

try:
    from float8 import FloatOverflowError
except ImportError:
    FloatOverflowError = Exception

MAX_STEPS = 1000


def to_signed8(val: int) -> int:
    val &= 0xFF
    return val - 256 if val >= 0x80 else val


class CPU:
    def __init__(self, memory, start_pc: int = 0x00):
        self.memory = memory
        self.registers = [0] * 16
        self.pc = start_pc & 0xFF
        self.ir = 0x0000
        self.steps = 0
        self.halted = False
        self.stop_reason = ""
        self.trace = []
        self.output_lines = []
        self.float8_add_fn = None
        self.float8_decode_fn = None

    def _execute(self, opcode, r, s, t, xy, exec_pc):
        if opcode == 0x0:
            self.halted = True
            self.stop_reason = "INVALID INSTRUCTION"
            return self.stop_reason

        if opcode == 0x4:
            self.registers[t] = self.registers[s] & 0xFF
            return f"R{t:X}={self.registers[t]:02X}"

        if opcode == 0x5:
            total = to_signed8(self.registers[s]) + to_signed8(self.registers[t])
            ovf = total < -128 or total > 127
            res = total & 0xFF
            self.registers[r] = res
            return f"R{r:X}={res:02X}" + (" (OVERFLOW)" if ovf else "")

        if opcode == 0x6:
            if self.float8_add_fn is None:
                self.halted = True
                self.stop_reason = "FLOAT OVERFLOW"
                return "FLOAT OVERFLOW"
            try:
                res = self.float8_add_fn(self.registers[s], self.registers[t]) & 0xFF
            except FloatOverflowError:
                self.halted = True
                self.stop_reason = "FLOAT OVERFLOW"
                return "FLOAT OVERFLOW"
            self.registers[r] = res
            return f"R{r:X}={res:02X}"

        if opcode == 0x7:
            self.registers[r] = (self.registers[s] | self.registers[t]) & 0xFF
            return f"R{r:X}={self.registers[r]:02X}"

        if opcode == 0x8:
            self.registers[r] = (self.registers[s] & self.registers[t]) & 0xFF
            return f"R{r:X}={self.registers[r]:02X}"

        if opcode == 0x9:
            self.registers[r] = (self.registers[s] ^ self.registers[t]) & 0xFF
            return f"R{r:X}={self.registers[r]:02X}"

        if opcode == 0xA:
            val = self.registers[r] & 0xFF
            for _ in range(t % 8):
                val = ((val >> 1) | ((val & 1) << 7)) & 0xFF
            self.registers[r] = val
            return f"R{r:X}={val:02X}"

        if opcode == 0xB:
            if self.registers[r] == self.registers[0]:
                self.pc = xy & 0xFF
                return f"PC={self.pc:02X}"
            return f"no jump (PC={self.pc:02X})"

        role_a_effect = execute_role_a_opcode(
            opcode,
            r,
            s,
            t,
            xy,
            self.registers,
            self.memory,
            self.output_lines,
            self.float8_decode_fn,
        )
        if role_a_effect is not None:
            return role_a_effect

        if opcode == 0xC:
            self.halted = True
            self.stop_reason = "HALT"
            return "HALT"

        self.halted = True
        self.stop_reason = "INVALID INSTRUCTION"
        return self.stop_reason

    def disassemble(self, ir):
        op = (ir >> 12) & 0xF
        r = (ir >> 8) & 0xF
        s = (ir >> 4) & 0xF
        t = ir & 0xF
        xy = ir & 0xFF

        names = {
            0x1: f"LOAD R{r:X}<-[{xy:02X}]",
            0x2: f"LOAD R{r:X}<-{xy:02X}",
            0x3: f"STORE [{xy:02X}]<-R{r:X}",
            0x4: f"MOVE R{t:X}<-R{s:X}",
            0x5: f"ADD R{r:X}<-R{s:X}+R{t:X}",
            0x6: f"FADD R{r:X}<-R{s:X}+R{t:X}",
            0x7: f"OR R{r:X}<-R{s:X}|R{t:X}",
            0x8: f"AND R{r:X}<-R{s:X}&R{t:X}",
            0x9: f"XOR R{r:X}<-R{s:X}^{t:X}",
            0xA: f"ROT R{r:X} right {t:X}",
            0xB: f"JUMP {xy:02X} if R{r:X}==R0",
            0xC: "HALT",
            0xD: f"ILOAD R{r:X}<-[R{t:X}]",
            0xE: f"ISTORE [R{t:X}]<-R{r:X}",
            0xF: f"OUT R{r:X} mode {t:X}",
        }
        return names.get(op, f"OP_{op:X} {ir:04X}")

    def _read(self, addr):
        addr &= 0xFF
        if hasattr(self.memory, "read"):
            return self.memory.read(addr) & 0xFF
        return self.memory[addr] & 0xFF

    def run(self, trace=False):
        while not self.halted:
            if self.steps >= MAX_STEPS:
                self.halted = True
                self.stop_reason = "STEP LIMIT REACHED"
                break

            exec_pc = self.pc
            self.ir = (self._read(exec_pc) << 8) | self._read((exec_pc + 1) & 0xFF)
            self.pc = (exec_pc + 2) & 0xFF
            self.steps += 1

            op = (self.ir >> 12) & 0xF
            r = (self.ir >> 8) & 0xF
            s = (self.ir >> 4) & 0xF
            t = self.ir & 0xF
            xy = self.ir & 0xFF

            effect = self._execute(op, r, s, t, xy, exec_pc)
            if self.halted and self.stop_reason != "STEP LIMIT REACHED":
                self.pc = exec_pc
            if trace:
                self.trace.append(...)

        return self


def run_cpu(memory, start_pc=0x00, trace=False, float8_add_fn=None, float8_decode_fn=None):
    cpu = CPU(memory=memory, start_pc=start_pc)
    cpu.float8_add_fn = float8_add_fn
    cpu.float8_decode_fn = float8_decode_fn
    cpu.run(trace=trace)
    return {
        "output_lines": cpu.output_lines,
        "trace_lines": cpu.trace,
        "stop_reason": cpu.stop_reason,
        "final_pc": cpu.pc,
        "steps": cpu.steps,
        "regs": cpu.registers,
    }
