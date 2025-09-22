INSTRUCOES = [ 'nop', 'hlt', 'add', 'nor', 'and', 'xor', 'rsh', 'lsh', 'ldi', 'adi', 'jmp', 'brh', 'cal', 'ret', 'lod', 'str' ]
REGISTRADORES = [ f'r{i}' for i in range(16) ]

def tradutor_or(linha):
    _, A, B, C = linha

    return [
        [ 'nor', A, B, C ],
        [ 'nor', C, C, C ],
    ]

TRADUTOR_INSTRUCOES = {
    # tradutor basico

    'nop': lambda x: [x],
    'hlt': lambda x: [x],
    'add': lambda x: [x],
    'nor': lambda x: [x],
    'and': lambda x: [x],
    'xor': lambda x: [x],
    'rsh': lambda x: [x],
    'lsh': lambda x: [x],
    'ldi': lambda x: [x],
    'adi': lambda x: [x],
    'jmp': lambda x: [x],
    'brh': lambda x: [x],
    'cal': lambda x: [x],
    'ret': lambda x: [x],
    'lod': lambda x: [x],
    'str': lambda x: [x],
    
    # tradutor composto
    'or': tradutor_or
    }

def operands_writer(token):
    opcode = INSTRUCOES.index(token[0])

    A = REGISTRADORES.index(token[1])
    B = REGISTRADORES.index(token[2])
    C = REGISTRADORES.index(token[3])

    return (opcode << 12) | (A << 8) | (B << 4) | C


def offset_writer(token):
   opcode = INSTRUCOES.index(token[0])

   A = REGISTRADORES.index(token[1])
   B = REGISTRADORES.index(token[2])
   offset = int(token[3])

   if offset < 0:
       offset = (~abs(offset) + 1) & 0xff

   return (opcode << 12) | (A << 8) | (B << 4) | offset

def immediate_writer(token):
   opcode = INSTRUCOES.index(token[0])

   A = REGISTRADORES.index(token[1])
   immediate = int(token[2])

   if immediate < 0:
       immediate = (~abs(immediate) + 1) & 0xff

   return (opcode << 12) | (A << 8) | immediate

CONDICOES = [ 'eq', 'nq', 'gt', 'lt' ]

def address_writer(token):
   opcode = INSTRUCOES.index(token[0])
   condicoes = CONDICOES.index(token[1])
   print(token)
   endereco = int(token[2])

   return (opcode << 12) | (condicoes << 10) | endereco

PARSER_INSTRUCOES = {
    'nop': lambda x: 0,
    'hlt': lambda x: 1 << 12,
    'add': operands_writer,
    'nor': operands_writer,
    'and': operands_writer,
    'xor': operands_writer,
    'rsh': lambda x: operands_writer(x[:1] + [ 'r0' ] + x[1:]),
    'lsh': lambda x: operands_writer(x[:1] + [ 'r0' ] + x[1:]),
    'ldi': immediate_writer,
    'adi': immediate_writer,
    'jmp': lambda x: address_writer(x[:1] + [ CONDICOES[0] ] + x[1:]),
    'brh': address_writer,
    'cal': lambda x: address_writer(x[:1] + [ CONDICOES[0] ] + x[1:]),
    'ret': lambda x: 13 << 12,
    'lod': offset_writer,
    'str': offset_writer,
}
