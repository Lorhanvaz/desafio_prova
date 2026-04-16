from abc import ABC
class Cliente:
    def __init__(self, endereco):
        self.endereco = endereco
        self.conta = []


    def realizar_transacao(self,conta, transacao):
        self.conta = conta
        transacao.registrar(conta)

    def adicionar_conta(self,conta):
        self.conta.append(conta)

class pessoa_fisica(Cliente):
    def __init__(self, cpf, nome, data_nascimento):
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento


class Conta:
    def __init__(self, numero, cliente):
        self._numero = numero
        self._saldo = 0
        self._agencia = "0004"
        self._cliente = cliente
        self._historico = historico()
    
    @classmethod
    def nova_conta(cls, cliente, numero):
        return cls(numero, cliente)
    
    @property
    def saldo(self):
        return self._saldo
    
    @property
    def numero(self):
        return self._numero
    
    @property
    def agencia(self):
        return self._agencia
    
    @property
    def cliente(self):
        return self._cliente
    
    @property
    def historico(self):
        return self._historico
    
    def sacar(self, valor):
        saldo = self.saldo

        if valor > self._saldo:
            print("Saldo insuficiente")
        elif valor > 0:
            self._saldo -= valor
            print("\nSaque realizado com sucesso!")
            return True
        else:
            print("Valor inválido para saque.")
            return False

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print("\nDepósito realizado com sucesso!")
            return True
        else: print("Valor inválido para depósito.")
        return False
    
class conta_corrente(Conta):
        def __init__(self, numero, cliente, limite=500, limite_saque_diario=3):    
            super().__init__(numero, cliente)
            self._limite = limite
            self._limite_saque_diario = limite_saque_diario
            def sacar(self, valor):
                numero_saques = len([transacao for transacao in self.historico.
                                     transacoes if transacao["tipo"] == saque.__name__]
                                     )

                excedeu_limite = valor > self._limite
                excedeu_saques = numero_saques >= self._limite_saque_diario

                if excedeu_limite:
                    print("Limite de saque excedido")
                elif excedeu_saques:
                    print("Limite de saques diários excedido")
                else:
                 return super().sacar(valor)
                return False
               
               def __str__(self):
                     return f"""\
                     Número: {self.numero}
                     Agência: {self.agencia}
                     Titular: {self.cliente.nome}
                     Saldo: R$ {self.saldo:.2f}
                     Limite: R$ {self._limite:.2f}
                     Limite de Saques Diários: {self._limite_saque_diario}"""
            def __init__(self):
                self.transacoes = []

            @property
            def transacoes(self):
                    return self._transacoes
                
            def adicionar_transacao(self, transacao):
                self._transacoes.append(transacao)






            