# main.py

from cpu_registers import CPU
from ram_and_memory_loader import memory

def main():
    cpu = CPU(memory)
    cpu.run()

if __name__ == "__main__":
    main()
