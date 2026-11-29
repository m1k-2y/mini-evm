# Mini EVM

A minimal Ethereum Virtual Machine (EVM) interpreter written in Python for learning about stack-based execution, opcodes, 256-bit arithmetic, and gas accounting.

> **Educational work in progress.** This is not a complete, consensus-compatible EVM and must not be used to validate Ethereum transactions or execute untrusted smart contracts.

## Getting started

Requires Python 3.10+. For testing, install `pytest`.

```bash
git clone https://github.com/m1k-2y/mini-evm.git
cd mini-evm
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
python main.py
```

Example input and output:

```text
Bytecodes : 600560030100
Gas_Limit : 100
[8]
```

The bytecode executes `PUSH1 5`, `PUSH1 3`, `ADD`, and `STOP`. It consumes 9 gas under the current model.

You can also call the interpreter directly:

```python
from evm import MINIEVM

vm = MINIEVM(bytes.fromhex("600560030100"), gas_limit=100)
vm.run()
assert vm.stack == [8]
assert vm.gas_remaining == 91
```

## Implemented opcodes

| Category | Opcode | Hex | Fixed gas |
| --- | --- | --- | ---: |
| Execution | STOP | `0x00` | 0 |
| Arithmetic | ADD | `0x01` | 3 |
| Arithmetic | MUL | `0x02` | 5 |
| Arithmetic | SUB | `0x03` | 3 |
| Arithmetic | DIV | `0x04` | 5 |
| Comparison | LT | `0x10` | 3 |
| Comparison | GT | `0x11` | 3 |
| Comparison | EQ | `0x14` | 3 |
| Comparison | ISZERO | `0x15` | 3 |
| Bitwise | AND | `0x16` | 3 |
| Bitwise | OR | `0x17` | 3 |
| Bitwise | NOT | `0x19` | 3 |
| Stack | POP | `0x50` | 2 |
| Stack | PUSH1 | `0x60` | 3 |
| Stack | DUP1 | `0x80` | 3 |
| Stack | SWAP1 | `0x90` | 3 |

These costs are charged by the current `step()` implementation. This is **not** a complete Ethereum gas schedule.

## Interpreter state and behavior

- `pc`: program counter for bytecode execution.
- `stack`: Python list (top of stack is the last element); maximum length **1,024**.
- `gas_remaining`: remaining gas, charged before each supported opcode executes.
- `memory`: a `bytearray` reserved for future memory operations.
- `storage`: dictionary reserved for future storage operations.
- `halted`: termination flag.

ADD, MUL, and SUB wrap modulo `2**256`; NOT uses a 256-bit mask. Stack underflow, stack overflow, and out-of-gas conditions raise `RuntimeError`. Unsupported opcodes raise `ValueError`. Empty bytecode and STOP halt the interpreter.

## Testing

```bash
python -m pytest -v
```

The repository currently contains **70 test functions** in `test_evm.py` covering arithmetic, bitwise and comparison operations, stack limits, boundary conditions, gas charges, and exceptions. This is the number of defined tests; it is not a claim that all tests have been independently verified here.

## Project structure

```text
mini-evm/
├── evm.py          # Interpreter, opcode methods, execution loop
├── main.py         # Interactive hex bytecode runner
└── test_evm.py     # pytest test cases
```

## Roadmap

- [x] Stack-based execution and program counter
- [x] Arithmetic, comparison, bitwise, and stack opcodes
- [x] 1,024-element stack limit and stack error handling
- [x] Fixed per-opcode gas charges and out-of-gas detection
- [ ] Complete MLOAD and implement MSTORE (32-byte big-endian words)
- [ ] Implement memory expansion and associated gas costs
- [ ] Implement JUMP, JUMPI, and JUMPDEST with destination validation
- [ ] Add step-by-step execution traces (PC, opcode, stack, gas, memory)
- [ ] Extend opcode support and correctness tests

### Known limitations

- `MLOAD` is **incomplete and not called by the opcode dispatcher**; memory and storage are not yet operational.
- `DIV` currently uses `int(value1 / value2)`, which can lose precision for large integers. Replacing it with exact integer division is a future correctness fix.
- Contract accounts, external calls, transactions, and full EVM state transitions are outside the current scope.

## Goal

Explore how a virtual machine executes instructions and enforces resource limits by implementing and testing its behavior from first principles.
