#!/bin/python3
import sys
from instrucoes import TRADUTOR_INSTRUCOES, PARSER_INSTRUCOES

arquivo_entrada = sys.argv[1]
arquivo_saida = sys.argv[2]

with open(arquivo_entrada, 'r') as descritor_entrada:
    conteudo = [ linha.lower() for linha in descritor_entrada.readlines() ]

# removendo comentarios
for i, linha in enumerate(conteudo):
    comentario_pos = linha.find('//')

    if comentario_pos != -1:
        conteudo[i] = linha[:comentario_pos]

# removendo espaços extras
conteudo = [ linha.split() for linha in conteudo if linha.split() ]

# satisfazendo macros
macros = []

for i, linha in enumerate(conteudo):
    if linha[0] != "#def": continue

    _, nome, *valor = linha
    macros.append((nome, valor))

macros = sorted(macros, key=lambda x: -len(x[0]))

conteudo = [ linha for linha in conteudo if not linha[0].startswith("#def")]

for i, linha in enumerate(conteudo):
    for macro, valor in macros:
        for j, token in enumerate(linha):
            if token == macro:
                conteudo[i] = conteudo[i][:j] + valor + conteudo[i][j+1:]

# tradução
tokens = []

for i, linha in enumerate(conteudo):
    if linha[0].startswith("."):
        tokens.append(linha)
        continue

    tradutor = TRADUTOR_INSTRUCOES.get(linha[0])

    if not tradutor:
        raise ValueError(f"instrucao \"{linha[0]}\" não existe")

    tokens += tradutor(linha)

simbolos = {}

tokens_enderecados = []

for token in tokens:
    if token[0].startswith('.'):
        simbolos[token[0]] = len(tokens_enderecados)
        continue

    tokens_enderecados.append(token)

for i, linha in enumerate(tokens_enderecados):
    for simbolo, endereco in simbolos.items():
        for j, token in enumerate(linha):
            if token == simbolo:
                tokens_enderecados[i][j] = str(endereco)

# parseamento
codigo = bytearray()

for token in tokens_enderecados:
    parser = PARSER_INSTRUCOES.get(token[0])
    instrucao = parser(token)

    codigo.append((instrucao >> 8) & 0xff)
    codigo.append((instrucao >> 0) & 0xff)

with open(arquivo_saida, 'wb') as descritor_saida:
    descritor_saida.write(codigo)
