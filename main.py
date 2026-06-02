class Cliente:
    
    def __init__(self,nome, cpf, telefone, email):
        
        self.nome = nome if self.validar_nome(nome) else None
        self.cpf = cpf if self.validar_cpf(cpf) else None
        self.telefone = telefone if self.validar_telefone(telefone) else None
        self.email = email if self.validar_email(email) else None
        6
class Banco:
    def __init__(self, nome, codigo, contas):
        
        self.nome = nome if len(nome) >= 3 else None
        self.codigo = codigo if codigo > 0 else None
        self.contas = []
        
class ContaBancaria:
    
    def __init__(self, numero, titular, banco, saldo):
        self.numero = numero
        self.titular = titular
        self.banco = banco
        self.saldo = saldo