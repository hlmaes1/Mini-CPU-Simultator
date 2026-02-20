# ram_and_memory_loader.py

"""
Memory loader for CPU simulator.

- Defines a 4 KB byte-addressable RAM
- Loads a sample summation loop program into memory
- Prints memory contents in a clean, aligned format
"""

MEMORY_SIZE = 4096  # 4 KB RAM

# Byte-addressable RAM
memory = [0] * MEMORY_SIZE

# Summation Loop Program (32-bit words)
program = [
    0x20080005,  # ADDI $t0, $zero, 5   # counter
    0x20090000,  # ADDI $t1, $zero, 0   # sum
    0x01284820,  # LOOP: ADD $t1, $t1, $t0
    0x2108FFFF,  # ADDI $t0, $t0, -1
    0x11000001,  # BEQ $t0, $zero, END
    0x1000FFFC,  # BEQ $0, $0, LOOP
    0xAC090000,  # END: SW $t1, 0($zero)
    0xFFFFFFFF   # HALT
]

def load_program(memory, program, start_address=0):
    """
    Load a list of 32-bit instructions into memory.

    Args:
        memory (list): byte-addressable memory
        program (list): list of 32-bit instructions
        start_address (int): starting byte address
    """
    addr = start_address
    for instr in program:
        # split 32-bit word into 4 bytes (MSB first)
        memory[addr]     = (instr >> 24) & 0xFF
        memory[addr + 1] = (instr >> 16) & 0xFF
        memory[addr + 2] = (instr >> 8)  & 0xFF
        memory[addr + 3] = instr & 0xFF
        addr += 4

# Load the program into RAM
load_program(memory, program)

# Print initial memory contents in a clean aligned format
print("Initial Memory Contents:")
for i in range(0, len(program) * 4, 4):
    word = (memory[i] << 24) | (memory[i + 1] << 16) | (memory[i + 2] << 8) | memory[i + 3]
    print(f"Address {i:02}: 0x{word:08X}")

