def read_operands(valor_memoria):
    return (valor_memoria >> 12) & 0xf, (valor_memoria >> 8) & 0xf, (valor_memoria >> 4) & 0xf, valor_memoria & 0xf 

def read_immediate(valor_memoria):
    return  (valor_memoria >> 12) & 0xf, (valor_memoria >> 8) & 0xf, valor_memoria & 0xff

def read_address(valor_memoria):
    return  (valor_memoria >> 12) & 0xf, (valor_memoria >> 10) & 0b11, valor_memoria & 0b1111111111


def nop_instrucao(emulador, valor_memoria):
    print("NOP")
    emulador.cpu.contador_programa += 1

def hlt_instrucao(emulador, valor_memoria):
    print("HLT")
    emulador.cpu.halt = True
    emulador.cpu.contador_programa += 1

def add_instrucao(emulador, valor_memoria):
    emulador.cpu.contador_programa += 1
    _, A, B, C = read_operands(valor_memoria)
    print(f"ADD - A: {A} B: {B} C: {C}")
    
    if C == 0: return
    
    valor = (emulador.cpu.registrador[A] + emulador.cpu.registrador[B]) & 0xff
 
    if valor >= 128:
        valor -= 256

    emulador.cpu.registrador[C] = valor % 256

    emulador.cpu.flag_zero = emulador.cpu.registrador[C] == 0
    emulador.cpu.flag_negative = (emulador.cpu.registrador[C] & 0b10000000) != 0


def nor_instrucao(emulador, valor_memoria):
    emulador.cpu.contador_programa += 1
    _, A, B, C = read_operands(valor_memoria)
    print(f"NOR - A: {A} B: {B} C: {C}")

    valor = ~(emulador.cpu.registrador[A] | emulador.cpu.registrador[B])

    if C != 0: 
        emulador.cpu.registrador[C] = valor

    emulador.cpu.flag_zero = valor == 0
    emulador.cpu.flag_negative = (valor & 0b10000000) != 0

def and_instrucao(emulador, valor_memoria):
    emulador.cpu.contador_programa += 1
    _, A, B, C = read_operands(valor_memoria)
    print(f"AND - A: {A} B: {B} C: {C}")
    
    valor = emulador.cpu.registrador[A] & emulador.cpu.registrador[B]

    if C != 0: 
        emulador.cpu.registrador[C] = valor

    emulador.cpu.flag_zero = valor == 0
    emulador.cpu.flag_negative = (valor & 0b10000000) != 0

def xor_instrucao(emulador, valor_memoria):
    emulador.cpu.contador_programa += 1
    _, A, B, C = read_operands(valor_memoria)
    print(f"XOR - A: {A} B: {B} C: {C}")
    
    valor = emulador.cpu.registrador[A] ^ emulador.cpu.registrador[B]

    if C != 0: 
        emulador.cpu.registrador[C] = valor

    emulador.cpu.flag_zero = valor == 0
    emulador.cpu.flag_negative = (valor & 0b10000000) != 0

def rsh_instrucao(emulador, valor_memoria):
    emulador.cpu.contador_programa += 1
    _, A, _, C = read_operands(valor_memoria)
    print(f"RSH - A: {A} C: {C}")
    
    valor = emulador.cpu.registrador[A] >> 1

    if C != 0: 
        emulador.cpu.registrador[C] = valor
    
    emulador.cpu.flag_zero = valor == 0
    emulador.cpu.flag_negative = (valor & 0b10000000) != 0

def lsh_instrucao(emulador, valor_memoria):
    emulador.cpu.contador_programa += 1
    _, A, _, C = read_operands(valor_memoria)
    print(f"LSH - A: {A} C: {C}")
    
    valor = emulador.cpu.registrador[A] << 1

    if C != 0: 
        emulador.cpu.registrador[C] =  valor

    emulador.cpu.flag_zero = valor == 0
    emulador.cpu.flag_negative = (valor & 0b10000000) != 0

def ldi_instrucao(emulador, valor_memoria):
    emulador.cpu.contador_programa += 1
    _, A, immediate = read_immediate(valor_memoria)
    print(f"LDI - A: {A} immediate: {immediate}")
    
    if A == 0: return
    
    emulador.cpu.registrador[A] = immediate

def adi_instrucao(emulador, valor_memoria):
    emulador.cpu.contador_programa += 1
    _, A, immediate = read_immediate(valor_memoria)
    print(f"ADI - A: {A} immediate: {immediate}")
    
    if A == 0: return

    valor = (emulador.cpu.registrador[A] + immediate) & 0xff

    if valor >= 128:
        valor -= 256

    emulador.cpu.registrador[A] = valor % 256

    emulador.cpu.flag_zero = emulador.cpu.registrador[A] == 0
    emulador.cpu.flag_negative = (emulador.cpu.registrador[A] & 0b10000000) != 0

def jmp_instrucao(emulador, valor_memoria):
    _, _, address = read_address(valor_memoria)
    print(f"JMP - address: {address}")
    emulador.cpu.contador_programa = address

def brh_instrucao(emulador, valor_memoria):
    _, condicao, address = read_address(valor_memoria)

    print(f"BRH - condicao: {condicao} address: {address}")

    # 00 ==
    # 01 !=
    # 10 >
    # 11 <

    match (condicao, emulador.cpu.flag_zero, emulador.cpu.flag_negative):
        case (0b00, True, _) | (0b01, False, _) | (0b10, _, False) | (0b11, _, True):
            emulador.cpu.contador_programa = address
        case _, _, _:
            emulador.cpu.contador_programa += 1
    
def cal_instrucao(emulador, valor_memoria):
    _, _, address = read_address(valor_memoria)
    print(f"CAL - address: {address}")
    emulador.call_stack.append(emulador.cpu.contador_programa + 1)
    emulador.cpu.contador_programa = address

def ret_instrucao(emulador, valor_memoria):
    print("RET")
    emulador.cpu.contador_programa = emulador.call_stack.pop(-1)

def lod_instrucao(emulador, valor_memoria):
    emulador.cpu.contador_programa += 1
    _, A, B, offset = read_operands(valor_memoria)
    print(f"LOD - A: {A} B: {B} offset: {offset}")

    if B == 0: return

    emulador.cpu.registrador[B] =  emulador.memoria_dado.ler(emulador.cpu.registrador[A] + offset)

def str_instrucao(emulador, valor_memoria):
    emulador.cpu.contador_programa += 1
    _, A, B, offset = read_operands(valor_memoria)
    print(f"STR - A: {A} B: {B} offset: {offset}")
    emulador.memoria_dado.escrever(emulador.cpu.registrador[A] + offset, emulador.cpu.registrador[B]) 


CONJUNTO_INSTRUCAO = [
   nop_instrucao,  # 00
   hlt_instrucao,  # 01
   add_instrucao,  # 02
   nor_instrucao,  # 03
   and_instrucao,  # 04
   xor_instrucao,  # 05
   rsh_instrucao,  # 06
   lsh_instrucao,  # 07
   ldi_instrucao,  # 08
   adi_instrucao,  # 09
   jmp_instrucao,  # 10
   brh_instrucao,  # 11
   cal_instrucao,  # 12
   ret_instrucao,  # 13
   lod_instrucao,  # 14
   str_instrucao,  # 15
]
