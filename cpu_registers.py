# cpu_registers.py

"""
CPU Simulator for a simple MIPS-like ISA.

This simulator performs:
- Fetch-Decode-Execute cycles
- Supports instructions: ADD, SUB, ADDI, LW, SW, BEQ, HALT
- Tracks registers, PC, instruction register (IR), and memory
- Prints cycle-by-cycle execution trace

Registers:
$zero = $0, $t0 = $8, $t1 = $9, $t2 = $10, ...
"""

MEMORY_SIZE = 4096

class CPU:
    def __init__(self, memory):
        """
        Initialize the CPU with memory.

        Args:
            memory (list): byte-addressable memory (list of 4096 bytes)
        """
        self.memory = memory
        self.pc = 0                 # Program Counter
        self.registers = [0] * 32   # 32 general-purpose registers
        self.ir = 0                 # Instruction Register
        self.cycle = 0              # Cycle counter
        self.halted = False

    def read_word(self, address):
        """
        Read a 32-bit word from memory at the given address.

        Args:
            address (int): byte address

        Returns:
            int: 32-bit word
        """
        b0 = self.memory[address]
        b1 = self.memory[address + 1]
        b2 = self.memory[address + 2]
        b3 = self.memory[address + 3]
        return (b0 << 24) | (b1 << 16) | (b2 << 8) | b3

    def store_word(self, address, value):
        """
        Store a 32-bit word into memory at the given address.

        Args:
            address (int): byte address
            value (int): 32-bit word
        """
        self.memory[address]     = (value >> 24) & 0xFF
        self.memory[address + 1] = (value >> 16) & 0xFF
        self.memory[address + 2] = (value >> 8) & 0xFF
        self.memory[address + 3] = value & 0xFF

    def fetch(self):
        """
        Fetch the instruction at PC into IR.
        Halts if HALT instruction encountered.
        """
        if self.pc >= len(self.memory):
            self.halted = True
            return
        self.ir = self.read_word(self.pc)
        print(f"\nFETCH: PC = {self.pc} IR = 0x{self.ir:08X}")

        if self.ir == 0xFFFFFFFF:
            print("HALT instruction encountered")
            self.halted = True

    def decode(self):
        """
        Decode the instruction in IR into fields.

        Returns:
            tuple: (opcode, rs, rt, rd, shamt, funct, imm)
        """
        instr = self.ir
        opcode = (instr >> 26) & 0x3F
        rs = (instr >> 21) & 0x1F
        rt = (instr >> 16) & 0x1F
        rd = (instr >> 11) & 0x1F
        shamt = (instr >> 6) & 0x1F
        funct = instr & 0x3F
        imm = instr & 0xFFFF
        if imm & 0x8000:  # sign-extend
            imm -= 0x10000

        opcode_str = self.opcode_name(opcode, funct)
        print("DECODE:")
        print(f"opcode: {opcode_str}")
        print(f"rs = {rs}, rt = {rt}, imm = {imm}")

        return opcode, rs, rt, rd, shamt, funct, imm

    def execute(self, opcode, rs, rt, rd, shamt, funct, imm):
        """
        Execute instruction based on opcode.

        Returns:
            int or None: branch offset if branch taken
        """
        print("Execution:")
        branch_offset = None

        if opcode == 0:  # R-Type
            if funct == 32:  # ADD
                self.registers[rd] = self.registers[rs] + self.registers[rt]
                print(f"${rd} = {self.registers[rd]}")
            elif funct == 34:  # SUB
                self.registers[rd] = self.registers[rs] - self.registers[rt]
                print(f"${rd} = {self.registers[rd]}")

        elif opcode == 8:  # ADDI
            self.registers[rt] = self.registers[rs] + imm
            print(f"${rt} = {self.registers[rt]}")

        elif opcode == 4:  # BEQ
            if self.registers[rs] == self.registers[rt]:
                print("branch taken")
                branch_offset = imm
            else:
                print("branch not taken")

        elif opcode == 43:  # SW
            address = self.registers[rs] + imm
            self.store_word(address, self.registers[rt])
            print(f"SW: Stored ${rt} ({self.registers[rt]}) into memory[{address}]")

        elif opcode == 35:  # LW
            address = self.registers[rs] + imm
            self.registers[rt] = self.read_word(address)
            print(f"LW: Loaded memory[{address}] into ${rt}")

        return branch_offset

    def step(self):
        """
        Perform one CPU cycle: fetch, decode, execute, update PC, and print registers.
        """
        print(f"\n===== Cycle {self.cycle + 1} =====")
        print(f"PC = {self.pc}")

        self.fetch()
        if self.halted:
            self.dump_registers()
            return

        opcode, rs, rt, rd, shamt, funct, imm = self.decode()
        branch_offset = self.execute(opcode, rs, rt, rd, shamt, funct, imm)

        # Default PC increment
        self.pc += 4
        if branch_offset is not None:
            self.pc += (branch_offset << 2)
            print(f"Execution: branch taken, PC = {self.pc}")

        self.registers[0] = 0  # enforce $zero
        self.dump_registers()
        self.cycle += 1

    def run(self):
        """
        Run the CPU until HALT instruction is encountered.
        """
        while not self.halted:
            self.step()

        print("\n--- CPU STOPPED ---")
        print(f"PC = {self.pc}")
        print(f"$t0 = {self.registers[8]}")
        print(f"$t1 = {self.registers[9]}")
        print(f"Memory[0] = {self.read_word(0)}")  # verify sum stored

    def opcode_name(self, opcode, funct):
        """
        Return human-readable opcode name.
        """
        if opcode == 0:
            return "R-Type"
        elif opcode == 8:
            return "ADDI"
        elif opcode == 4:
            return "BEQ"
        elif opcode == 35:
            return "LW"
        elif opcode == 43:
            return "SW"
        else:
            return "UNKNOWN"

    def dump_registers(self):
        """
        Print all 32 registers in clean aligned format (4 per row).
        """
        print("Registers:")
        for i in range(0, 32, 4):
            print(
                f"${i:02}={self.registers[i]:6}  "
                f"${i+1:02}={self.registers[i+1]:6}  "
                f"${i+2:02}={self.registers[i+2]:6}  "
                f"${i+3:02}={self.registers[i+3]:6}"
            )
