import argparse
import sys
from memory import Memory, parse_program_file

try:
    from float8 import decode_float8, add_float8, FloatOverflowError
except ImportError:
    decode_float8 = None
    add_float8 = None
    FloatOverflowError = Exception

try:
    from cpu import run_cpu
except ImportError:
    run_cpu = None


def parse_start_address(start_str):
    if len(start_str) != 2 or not all(c in "0123456789ABCDEFabcdef" for c in start_str):
        raise ValueError(f"Invalid --start address: '{start_str}'")
    return int(start_str, 16) & 0xFF


def print_final_state(stop_reason, pc, steps, regs, memory):
    print("FINAL STATE:")
    clean_reason = stop_reason.split(" at PC=")[0]
    print(f"{clean_reason} at PC={pc:02X} after {steps} steps")
    reg_line_1 = " ".join(f"R{i:X}={regs[i]:02X}" for i in range(8))
    reg_line_2 = " ".join(f"R{i:X}={regs[i]:02X}" for i in range(8, 16))
    print(reg_line_1)
    print(reg_line_2)
    if memory.changed:
        changed_str = ", ".join(f"[{addr:02X}]={memory.read(addr):02X}" for addr in sorted(memory.changed))
        print(f"Changed memory: {changed_str}")
    else:
        print("Changed memory: none")


def main():
    parser = argparse.ArgumentParser(description="Vole Machine Simulator")
    parser.add_argument("program_file", help="Path to machine code file")
    parser.add_argument("--trace", action="store_true", help="Print execution trace")
    parser.add_argument("--start", default="00", help="Starting PC address in hex (default: 00)")
    args = parser.parse_args()

    try:
        start_pc = parse_start_address(args.start)
    except ValueError as exc:
        print(f"ERROR: {exc}")
        sys.exit(1)

    mem = Memory()
    errors = parse_program_file(args.program_file, mem)
    if errors:
        print("LOAD ERRORS:")
        for err in errors:
            print(err)
        print(f"{len(errors)} error(s) found. Program not run.")
        return

    if run_cpu is None:
        print("ERROR: cpu.py (run_cpu) is not integrated yet.")
        sys.exit(1)

    result = run_cpu(
        memory=mem,
        start_pc=start_pc,
        trace=args.trace,
        float8_add_fn=add_float8,
        float8_decode_fn=decode_float8,
    )

    print("OUTPUT:")
    for line in result["output_lines"]:
        print(line)

    if args.trace:
        print("TRACE:")
        for tline in result["trace_lines"]:
            print(tline)

    print_final_state(
        result["stop_reason"],
        result["final_pc"],
        result["steps"],
        result["regs"],
        mem,
    )


if __name__ == "__main__":
    main()
