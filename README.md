# README.md

Mini CPU Simulator Project

I. Overview

This project implements a simple MIPS-like CPU simulator in Python.
It includes:

- CPU: `cpu_registers.py` — simulates a 32-register CPU with a program
counter, fetch-decode-execute cycle, and branch support.

- Memory Loader: `ram_and_memory_loader.py` — initializes a
byte-addressable RAM and loads a sample summation loop program.

- ISA definitions: `isa.py` — contains register names, opcode values,
and R-type function codes.

- Main program: `main.py` — instantiates the CPU and runs the loaded
program.

The simulator executes a small summation loop, storing the result in
memory[0].

II. Design Summary

The CPU simulator is designed as a modular Python program that mimics a
simple MIPS-like processor with 32 general-purpose registers and a program
counter. The core CPU class implements the fetch-decode-execute cycle,
supporting R-type arithmetic, immediate operations, memory load/store,
and conditional branching. Instructions are stored in a byte-addressable
RAM, loaded via ram_and_memory_loader.py, while isa.py provides symbolic
mappings for registers, opcodes, and R-type function codes. Each cycle
prints a detailed execution trace including the current instruction,
decoded fields, register updates, and branch behavior. Registers are
formatted cleanly for readability, and memory writes are verified after
execution. The architecture separates CPU logic, memory initialization,
and instruction definitions, ensuring clarity, modularity, and easy
extension for additional instructions or test programs.


III. Requirements

- Python 3.x
- No external dependencies required

IV. Running the Simulator

1. Make sure all Python files (`main.py`, `cpu_registers.py`, `ram_and_memory_loader.py`, `isa.py`) are in the same directory.
2. Open a terminal in that directory.
3. Run the main program:

```bash
python main.py

V. Expected Output

The simulator prints:

1. Memory Initialization:
Displays each instruction loaded into RAM in hex format, aligned by address.

Example:

Address 00: 0x20080005
Address 04: 0x20090000
...


2. Execution Trace:
Each CPU cycle includes:

- Cycle number

- Program counter (PC)

- Fetched instruction (hex)

- Decoded opcode, registers, and immediate values

- Execution details (register updates, branches)

- Formatted register dump (4 per line)

Example:

===== Cycle 1 =====
PC = 0
FETCH: PC = 0 IR = 0x20080005
DECODE:
opcode: ADDI
rs = 0, rt = 8, imm = 5
Execution:
$8 = 5
Registers:
$00=     0  $01=     0  $02=     0  $03=     0
$04=     0  $05=     0  $06=     0  $07=     0
$08=     5  $09=     0  $10=     0  $11=     0
...


3. Final State:
After HALT instruction:

- PC value

- $t0 and $t1 values

- Result stored in Memory[0]

Example:

--- CPU STOPPED ---
PC = 28
$t0 = 0
$t1 = 15
Memory[0] = 15

VI. Notes

- Register $0 ($zero) is always 0.

- Branches are correctly handled using signed immediate offsets.

- The summation loop demonstrates the CPU’s fetch-decode-execute cycle,
arithmetic, branching, and memory store operations.

VII. Deliverables

- cpu_registers.py — CPU simulator source code

- ram_and_memory_loader.py — program loader with aligned memory printout

- isa.py — instruction set definitions

- main.py — program entry point

- Execution trace (printed when running main.py)

-Short report / README (this document) documenting design and usage
