
class Funcionarios():
    def __init__(self,nome,cpf,salario):
        self.nome = nome
        self.cpf = cpf
        self.salario = salario
    def retornaPagamento(self):
        pass


class Setores():
    def __init__(self,nome):
        self.nome = nome
        self.funcionarios = []
        
    def calcularFolhaSetor(self):#calcula o total da folha de pagamento do setor
        soma = 0
        for func in self.funcionarios:
            pagamento = func.retornaPagamento()
            soma += pagamento
            print(f"Setor: {self.nome} Funcionário: {func.nome} - Salário com adicionais: R$ {pagamento:.2f}")
            print("-----------------------------------")
        return soma
            
    def adicionarFuncionario(self,funcionario):#add funcionario na lista
        self.funcionarios.append(funcionario)
       # for func in self.funcionarios:
            #print(f"Funcionário: {func.nome} - CPF: {func.cpf} - Salário: R$ {func.salario:.2f} {self.nome}")
        
class Supermercado():
    def __init__(self,nome):
        self.nome = nome
        self.setores = []
        
        self.iniciarSetores()
        
    def iniciarSetores(self): #criar setores que existem no supermercado
        setor_acougue = Setores("AÇOUGUE")
        setor_estoque = Setores("ESTOQUE")
        setor_caixa = Setores("CAIXA")
        setor_gerencia = Setores("GERÊNCIA")
        
        self.setores.append(setor_acougue)
        self.setores.append(setor_estoque)
        self.setores.append(setor_caixa)
        self.setores.append(setor_gerencia)
        
    funcionario = None
    def contratar_funcionario(self):#Cadastra o funcionário no sistema e o adiciona ao setor escolhido
        nome = input("Digite o nome do funcionário: ").upper()
        cpf = input("Digite o CPF do funcionário: ")
        salario = float(input("Digite o salário do funcionário: "))
        for i, setor_list in enumerate(self.setores):
            print(f"({i+1}) {setor_list.nome}")
        setor_escolhido_obj = None
        try:
            setor = int(input("Digite o setor que o funcionário irá trabalhar: "))
            setor_escolhido_obj = self.setores[setor - 1]
        except ValueError: 
            print("Setor inválido. Funcionário não cadastrado.")
            return
        match setor:
            case 1:
                funcionario = Acogueiro(nome,cpf,salario)
                setor_escolhido_obj.adicionarFuncionario(funcionario) #chama o método da classe Setores para adicionar o funcionário
                print(f"Funcionário {nome} cadastrado no setor de Açougue.")
            case 2:
                funcionario = Estoquista(nome,cpf,salario)
                setor_escolhido_obj.adicionarFuncionario(funcionario)
                print(f"Funcionário {nome} cadastrado no setor de Estoque.")
            case 3:
                funcionario = Caixa(nome,cpf,salario)
                setor_escolhido_obj.adicionarFuncionario(funcionario)
                print(f"Funcionário {nome} cadastrado no setor de Caixa.")
            case 4:
                funcionario = Gerente(nome,cpf,salario)
                setor_escolhido_obj.adicionarFuncionario(funcionario)
                print(f"Funcionário {nome} cadastrado no setor de Gerência.")
                
    def selecionarFolhaSetor(self):
        print("\n--- Folha de Pagamento por Setor Específico ---")
        
        print("Escolha o setor que deseja calcular:")
        for i, setor in enumerate(self.setores):
            print(f"({i+1}) {setor.nome}")
        try:
            # 2. PEGA O NÚMERO
            escolha = int(input("Digite o número do setor: "))
            setor_escolhido = self.setores[escolha - 1]# Pega o objeto Setor escolhido
        except (ValueError, IndexError): # Pega erro de digitação e número fora do range
            print("Seleção inválida. Operação cancelada.")
            return 

        print(f"\n--- Folha de pagamento do setor {setor_escolhido.nome} ---")
        soma_do_setor = setor_escolhido.calcularFolhaSetor() 
        
        print("-----------------------------------")
        print(f"Total do Setor: R$ {soma_do_setor:.2f}")
    
    def calculaFolhaTotal(self):
        soma_total = 0
        print(f"Folha de pagamento total do supermercado {self.nome}:")
        for setor in self.setores:
           soma_total = setor.calcularFolhaSetor() + soma_total# chama o método da classe Setores para calcular total (setor por setor)
        print(f"Gasto salarial total do supermecado {self.nome}: {soma_total:.2f}")
            
        
    
class Acogueiro(Funcionarios):
    def __init__(self,nome,cpf,salario):
        super().__init__(nome,cpf,salario)
    def retornaPagamento(self):
        adicional = self.salario * 0.4 #adicional de periculosidade
        return  self.salario + adicional

class Estoquista(Funcionarios):
    def __init__(self,nome,cpf,salario):
        super().__init__(nome,cpf,salario)
    def retornaPagamento(self):
        adicional = self.salario * 0.2 #adicional de insalubridade
        return  self.salario + adicional
    
class Caixa(Funcionarios):
    def __init__(self,nome,cpf,salario):
        super().__init__(nome,cpf,salario)
    def retornaPagamento(self):
        adicional = self.salario * 0.1 #adicional de quebra de caixa
        return  self.salario + adicional

class Gerente(Funcionarios):
    def __init__(self,nome,cpf,salario):
        super().__init__(nome,cpf,salario)
    def retornaPagamento(self):
        adicional = self.salario * 0.5 #adicional de gerência
        return  self.salario + adicional
    
def menu():
    print("\n")
    print(" ----------- MENU ------------")
    print("(1) Cadastrar Funcionário")
    print("(2) Imprimir Folha de Pagamento por Setor")
    print("(3) Imprimir Folha de Pagamento total do Supermercado:")
    print("(4)  Sair")
    


if __name__ == "__main__":
    supermercado = Supermercado("Bom Sucesso")
    while True:
        menu()
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Opção inválida. Digite um número.")
            continue
        match opcao:
            case 1:
                supermercado.contratar_funcionario()
            case 2: 
               supermercado.selecionarFolhaSetor()
                
            case 3:
                supermercado.calculaFolhaTotal()
            case 4:
                print("Saindo do sistema...")
                break
            
    
            
            
           
            
