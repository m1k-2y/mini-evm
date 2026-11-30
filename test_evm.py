from evm import MINIEVM
import pytest

def test_add():

    bytecode = bytes.fromhex("600560030100")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [8]

    assert test_evm.pc == 5
    
def test_push1():

    bytecode = bytes.fromhex("600A00")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [10]

    assert test_evm.pc == 2

def test_stop():

    bytecode = bytes.fromhex("006005")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == []

    assert test_evm.pc == 0

    assert test_evm.halted == True
    
def test_empty_bytecode():

    bytecode = bytes.fromhex("")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == []

    assert test_evm.pc == 0

    assert test_evm.halted == True

def test_add_stack_underflow_zero_element():

    bytecode = bytes.fromhex("0100")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()
        
def test_add_stack_underflow_one_element():

    bytecode = bytes.fromhex("60050100")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()
        
def test_unsupported_opcode():

    bytecode = bytes.fromhex("FE00")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(ValueError, match="Unsupported Opcode"):
        test_evm.run()

def test_push1_zero_data():

    bytecode = bytes.fromhex("60")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

    assert test_evm.pc == 2

def test_add_overflow():

    bytecode = bytes.fromhex("0100")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.stack = [2 ** 256 - 1, 1]

    test_evm.run()

    assert test_evm.stack == [0]

def test_mul():

    bytecode = bytes.fromhex("600560030200")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [15]

    assert test_evm.pc == 5

def test_mul_zero():

    bytecode = bytes.fromhex("600560000200")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

def test_mul_stack_underflow():

    bytecode = bytes.fromhex("60050200")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_mul_overflow():

    bytecode = bytes.fromhex("0200")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.stack = [2 ** 255, 2]

    test_evm.run()

    assert test_evm.stack == [0]

def test_sub():

    bytecode = bytes.fromhex("600360050300")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [2]

    assert test_evm.pc == 5

def test_sub_stack_underflow():

    bytecode = bytes.fromhex("60050300")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_sub_overflow():

    bytecode = bytes.fromhex("600560030300")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [2 ** 256 -2]

def test_div():

    bytecode = bytes.fromhex("6002600A0400")
    
    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [5]

    assert test_evm.pc == 5

def test_round_down():

    bytecode = bytes.fromhex("600260070400")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [3]

    assert test_evm.pc == 5

def test_zero_division():

    bytecode = bytes.fromhex("600060100400")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

    assert test_evm.pc == 5

def test_div_stack_underflow():

    bytecode = bytes.fromhex("60100400")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_pop():

    bytecode = bytes.fromhex("600560075000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [5]

    assert test_evm.pc == 5

def test_pop_single():

    bytecode = bytes.fromhex("60055000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == []

    assert test_evm.pc == 3

def test_pop_empty():

    bytecode = bytes.fromhex("5000")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_dup1():

    bytecode = bytes.fromhex("60058000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [5, 5]

    assert test_evm.pc == 3

def test_dup1_multiple():

    bytecode = bytes.fromhex("600360058000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [3, 5, 5]

    assert test_evm.pc == 5

def test_dup1_stack_underflow():

    bytecode = bytes.fromhex("8000")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_swap1():

    bytecode = bytes.fromhex("600560039000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [3, 5]

    assert test_evm.pc == 5

def test_swap1_multiple():

    bytecode = bytes.fromhex("6003600560079000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [3, 7, 5]

    assert test_evm.pc == 7

def test_swap1_empty():

    bytecode = bytes.fromhex("9000")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_swap_single():

    bytecode = bytes.fromhex("60039000")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_lt_less_than():

    bytecode = bytes.fromhex("600A60051000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [1]

    assert test_evm.pc == 5

def test_lt_greater_than():

    bytecode = bytes.fromhex("6005600A1000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

    assert test_evm.pc == 5

def test_lt_equal():

    bytecode = bytes.fromhex("600560051000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

    assert test_evm.pc == 5

def test_lt_stack_underflow():

    bytecode = bytes.fromhex("60051000")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_gt_grater_than():

    bytecode = bytes.fromhex("6005600A1100")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [1]

    assert test_evm.pc == 5

def test_gt_less_than():

    bytecode = bytes.fromhex("600A60051100")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

    assert test_evm.pc == 5

def test_gt_equal():

    bytecode = bytes.fromhex("600560051100")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

    assert test_evm.pc == 5

def test_gt_stack_underflow():

    bytecode = bytes.fromhex("60051100")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_eq_less_than():

    bytecode = bytes.fromhex("600A60051400")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

    assert test_evm.pc == 5

def test_eq_greater_than():

    bytecode = bytes.fromhex("6005600A1400")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

    assert test_evm.pc == 5

def test_eq_equal():

    bytecode = bytes.fromhex("600560051400")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [1]

    assert test_evm.pc == 5

def test_eq_stack_underflow():

    bytecode = bytes.fromhex("60051400")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_iszero_true():

    bytecode = bytes.fromhex("60001500")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [1]

    assert test_evm.pc == 3

def test_iszero_false():

    bytecode = bytes.fromhex("60051500")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

    assert test_evm.pc == 3

def test_iszero_multiple():

    bytecode = bytes.fromhex("600560001500")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [5, 1]

    assert test_evm.pc == 5

def test_iszero_stack_underflow():

    bytecode = bytes.fromhex("1500")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_and():

    bytecode = bytes.fromhex("600C600A1600")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [8]

    assert test_evm.pc == 5

def test_and_zero():

    bytecode = bytes.fromhex("600A60001600")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [0]

    assert test_evm.pc == 5

def test_and_underflow():

    bytecode = bytes.fromhex("1600")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_or():

    bytecode = bytes.fromhex("600C600A1700")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [14]

    assert test_evm.pc == 5

def test_or_zero():

    bytecode = bytes.fromhex("600560001700")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [5]

    assert test_evm.pc == 5

def test_or_underflow():

    bytecode = bytes.fromhex("1700")

    test_evm = MINIEVM(bytecode, 1000000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_not_zero():

    bytecode = bytes.fromhex("60001900")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [2 ** 256 - 1]

    assert test_evm.pc == 3

def test_not_one():

    bytecode = bytes.fromhex("60011900")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.run()

    assert test_evm.stack == [2 ** 256 - 2]

    assert test_evm.pc == 3

def test_not_underflow():

    bytecode = bytes.fromhex("1900")

    test_evm = MINIEVM(bytecode, 100000)

    with pytest.raises(RuntimeError, match="Stack Underflow"):
        test_evm.run()

def test_push1_limit():

    bytecode = bytes.fromhex("600A00")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.stack = [0] * 1023

    test_evm.run()

    assert len(test_evm.stack) == 1024

def test_push1_overflow():

    bytecode = bytes.fromhex("600A00")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.stack = [0] * 1024

    with pytest.raises(RuntimeError, match="Stack Overflow"):
        test_evm.run()

def test_dup1_limit():

    bytecode = bytes.fromhex("8000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.stack = [0] * 1023

    test_evm.run()

    assert len(test_evm.stack) == 1024

def test_dup1_overflow():

    bytecode = bytes.fromhex("8000")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.stack = [0] * 1024

    with pytest.raises(RuntimeError, match="Stack Overflow"):
        test_evm.run()

def test_add_full_stack():

    bytecode = bytes.fromhex("0100")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.stack = [0] * 1024

    test_evm.run()

    assert len(test_evm.stack) == 1023

def test_not_full_stack():

    bytecode = bytes.fromhex("1900")

    test_evm = MINIEVM(bytecode, 100000)

    test_evm.stack = [0] * 1024

    test_evm.run()

    assert len(test_evm.stack) == 1024

def test_push1_consume_gas():

    bytecode = bytes.fromhex("600A00")

    test_evm = MINIEVM(bytecode, 10)

    test_evm.run()

    assert test_evm.gas_remaining == 7

def test_add_consume_gas():

    bytecode = bytes.fromhex("600160020100")

    test_evm = MINIEVM(bytecode, 10)

    test_evm.run()

    assert test_evm.gas_remaining == 1

def test_mul_consume_gas():

    bytecode = bytes.fromhex("600360040200")

    test_evm = MINIEVM(bytecode, 11)

    test_evm.run()

    assert test_evm.gas_remaining == 0

def test_out_of_gas():

    bytecode = bytes.fromhex("600160020100")

    test_evm = MINIEVM(bytecode, 8)

    with pytest.raises(RuntimeError, match="Out of Gas"):
        test_evm.run()

    assert test_evm.stack == [1, 2]

    assert test_evm.pc == 4

def test_exactly_consume_gas():

    bytecode = bytes.fromhex("6005600200")

    test_evm = MINIEVM(bytecode, 6)

    test_evm.run()

    assert test_evm.stack == [5, 2]

def test_stop_consume_gas():

    bytecode = bytes.fromhex("00")

    test_evm = MINIEVM(bytecode, 5)

    test_evm.run()

    assert test_evm.gas_remaining == 5

def test_consume_gas():

    bytecode = bytes.fromhex("")

    test_evm = MINIEVM(bytecode, 10)

    test_evm.consume_gas(3)

    assert test_evm.gas_remaining == 7

def test_consume_gas_exact():

    bytecode = bytes.fromhex("")

    test_evm = MINIEVM(bytecode, 10)

    test_evm.consume_gas(10)

    assert test_evm.gas_remaining == 0

def test_consume_gas_over():

    bytecode = bytes.fromhex("")

    test_evm = MINIEVM(bytecode, 10)

    with pytest.raises(RuntimeError, match="Out of Gas"):
        test_evm.consume_gas(15)

def test_mload_basic():

    bytecode = bytes.fromhex("60005100")

    test_evm = MINIEVM(bytecode, 10)

    test_evm.memory = bytearray(32)

    test_evm.memory[31] = 42

    test_evm.run()

    assert test_evm.stack == [42]

    
