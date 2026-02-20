#isa.py

# register name -> number (green sheet)

REGS = {
    '$zero': 0,
    '$at':   1,
    '$v0':   2, '$v1': 3,
    '$a0':   4, '$a1': 5, '$a2': 6, '$a3': 7,
    '$t0':   8, '$t1': 9, '$t2': 10, '$t3': 11,
    '$t4':   12, '$t5': 13, '$t6': 14, '$t7': 15,
    '$s0':   16
}

# opcode values
OPCODES = {
    'R':    0x00,   # R-type uses funct to distinguish
    'ADDI': 0x08,   # I-type
    'LW':   0x23,
    'SW':   0x2B,
    'BEQ':  0x04
}

# funct codes for R-type
FUNCTS = {
    'ADD': 0x20,
    'SUB': 0x22,
    'AND': 0x24,
    'OR':  0x25
}

# bit masks/shifts for decoding
OPCODE_MASK = 0xFC000000 # top 6 bits
RS_MASK     = 0x03E00000 # bits 25-21
RT_MASK     = 0x001F0000 # bits 20-16
RD_MASK     = 0x0000F800 # bits 15-11
SHAMT_MASK  = 0x000007C0 # bits 10-6
FUNCT_MASK  = 0x0000003F # bits 5-0
IMM_MASK    = 0x0000FFFF # lower 16 bits

# shifts
OPCODE_SHIFT = 26
RS_SHIFT     = 21
RT_SHIFT     = 16
RD_SHIFT     = 11
SHAMT_SHIFT  = 6
