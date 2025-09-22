from instrucao import CONJUNTO_INSTRUCAO 

class CPU:
    def __init__(self):
        self.halt = False
        self.contador_programa = 0
        self.flag_zero = False
        self.flag_negative = False
        self.registrador = [ 0 ] * 16

class Memoria:
    def __init__(self, tamanho):
        self.tamanho = tamanho # em endereços
        self.data = [ 0 ] * self.tamanho

    def ler(self, endereco):
        return self.data[endereco]

    def escrever(self, endereco, valor):
        self.data[endereco] = valor

class Emulador:
    def __init__(self):
        self.cpu = CPU()
        self.memoria_instrucao = Memoria(512)
        self.memoria_dado = Memoria(128)
        self.call_stack = []
    
    def load(self, arquivo):
        endereco  = 0
        with open(arquivo, 'rb') as descritor_arquivo:
            while True:
                h = descritor_arquivo.read(1)

                if not h: break;

                l = descritor_arquivo.read(1)

                if not l: break;

                h = int.from_bytes(h)
                l = int.from_bytes(l)

                self.memoria_instrucao.escrever(endereco, (h << 8) | l)
                endereco += 1

    def run(self):
        
        while not self.cpu.halt:
            valor_memoria = self.memoria_instrucao.ler(self.cpu.contador_programa)
           
            opcode = valor_memoria >> 12;

            instrucao = CONJUNTO_INSTRUCAO[opcode]

            instrucao(self, valor_memoria)




emulador = Emulador()
emulador.load('./saida.bin')
emulador.run()


counter = 0
for v in emulador.memoria_dado.data:
    print(counter, f"{v:016b}")
    counter+=1
    if counter == 29:
        break
