import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from projeto_piloto import Supermercado, Acogueiro, Estoquista, Caixa, Gerente

class InterfaceSupermercado:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gerenciamento - Supermercado")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f0f0")
        
        # Inicializar o supermercado
        self.supermercado = Supermercado("Bom Sucesso")
        
        # Criar interface
        self.criar_interface()
        
    def criar_interface(self):
        # Título
        titulo = tk.Label(
            self.root, 
            text="Sistema de Gerenciamento de Funcionários",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0",
            fg="#2c3e50"
        )
        titulo.pack(pady=10)
        
        # Frame principal com abas
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Aba 1: Cadastrar Funcionário
        self.frame_cadastro = ttk.Frame(notebook)
        notebook.add(self.frame_cadastro, text="Cadastrar Funcionário")
        self.criar_aba_cadastro()
        
        # Aba 2: Folha por Setor
        self.frame_folha_setor = ttk.Frame(notebook)
        notebook.add(self.frame_folha_setor, text="Folha por Setor")
        self.criar_aba_folha_setor()
        
        # Aba 3: Folha Total
        self.frame_folha_total = ttk.Frame(notebook)
        notebook.add(self.frame_folha_total, text="Folha Total")
        self.criar_aba_folha_total()
        
        # Aba 4: Listar Funcionários
        self.frame_listar = ttk.Frame(notebook)
        notebook.add(self.frame_listar, text="Listar Funcionários")
        self.criar_aba_listar()
    
    def criar_aba_cadastro(self):
        # Frame para o formulário
        frame_form = ttk.LabelFrame(self.frame_cadastro, text="Dados do Funcionário", padding=20)
        frame_form.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Nome
        tk.Label(frame_form, text="Nome:", font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.entry_nome = tk.Entry(frame_form, width=40, font=("Arial", 10))
        self.entry_nome.grid(row=0, column=1, pady=5, padx=10)
        
        # CPF
        tk.Label(frame_form, text="CPF:", font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=5)
        self.entry_cpf = tk.Entry(frame_form, width=40, font=("Arial", 10))
        self.entry_cpf.grid(row=1, column=1, pady=5, padx=10)
        
        # Salário
        tk.Label(frame_form, text="Salário (R$):", font=("Arial", 10)).grid(row=2, column=0, sticky=tk.W, pady=5)
        self.entry_salario = tk.Entry(frame_form, width=40, font=("Arial", 10))
        self.entry_salario.grid(row=2, column=1, pady=5, padx=10)
        
        # Setor
        tk.Label(frame_form, text="Setor:", font=("Arial", 10)).grid(row=3, column=0, sticky=tk.W, pady=5)
        self.combo_setor = ttk.Combobox(frame_form, width=37, state="readonly", font=("Arial", 10))
        self.combo_setor['values'] = ("AÇOUGUE", "ESTOQUE", "CAIXA", "GERÊNCIA")
        self.combo_setor.grid(row=3, column=1, pady=5, padx=10)
        
        # Botão Cadastrar
        btn_cadastrar = tk.Button(
            frame_form, 
            text="Cadastrar Funcionário",
            command=self.cadastrar_funcionario,
            bg="#3498db",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=5,
            cursor="hand2"
        )
        btn_cadastrar.grid(row=4, column=0, columnspan=2, pady=20)
        
        # Área de mensagens
        self.text_mensagem = scrolledtext.ScrolledText(
            frame_form, 
            height=8, 
            width=50,
            font=("Arial", 9),
            wrap=tk.WORD
        )
        self.text_mensagem.grid(row=5, column=0, columnspan=2, pady=10, sticky=tk.W+tk.E)
        self.text_mensagem.config(state=tk.DISABLED)
    
    def criar_aba_folha_setor(self):
        # Frame para seleção de setor
        frame_selecao = ttk.LabelFrame(self.frame_folha_setor, text="Selecionar Setor", padding=20)
        frame_selecao.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(frame_selecao, text="Setor:", font=("Arial", 10)).pack(side=tk.LEFT, padx=10)
        self.combo_setor_folha = ttk.Combobox(frame_selecao, width=30, state="readonly", font=("Arial", 10))
        self.combo_setor_folha['values'] = ("AÇOUGUE", "ESTOQUE", "CAIXA", "GERÊNCIA")
        self.combo_setor_folha.pack(side=tk.LEFT, padx=10)
        
        btn_calcular = tk.Button(
            frame_selecao,
            text="Calcular Folha",
            command=self.calcular_folha_setor,
            bg="#27ae60",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=5,
            cursor="hand2"
        )
        btn_calcular.pack(side=tk.LEFT, padx=10)
        
        # Área de resultado
        frame_resultado = ttk.LabelFrame(self.frame_folha_setor, text="Resultado", padding=10)
        frame_resultado.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.text_folha_setor = scrolledtext.ScrolledText(
            frame_resultado,
            height=20,
            font=("Courier", 10),
            wrap=tk.WORD
        )
        self.text_folha_setor.pack(fill=tk.BOTH, expand=True)
        self.text_folha_setor.config(state=tk.DISABLED)
    
    def criar_aba_folha_total(self):
        # Frame para botão
        frame_botao = ttk.Frame(self.frame_folha_total)
        frame_botao.pack(fill=tk.X, padx=10, pady=10)
        
        btn_calcular_total = tk.Button(
            frame_botao,
            text="Calcular Folha Total do Supermercado",
            command=self.calcular_folha_total,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10,
            cursor="hand2"
        )
        btn_calcular_total.pack()
        
        # Área de resultado
        frame_resultado = ttk.LabelFrame(self.frame_folha_total, text="Folha de Pagamento Total", padding=10)
        frame_resultado.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.text_folha_total = scrolledtext.ScrolledText(
            frame_resultado,
            height=20,
            font=("Courier", 10),
            wrap=tk.WORD
        )
        self.text_folha_total.pack(fill=tk.BOTH, expand=True)
        self.text_folha_total.config(state=tk.DISABLED)
    
    def criar_aba_listar(self):
        # Frame para botão
        frame_botao = ttk.Frame(self.frame_listar)
        frame_botao.pack(fill=tk.X, padx=10, pady=10)
        
        btn_listar = tk.Button(
            frame_botao,
            text="Atualizar Lista de Funcionários",
            command=self.listar_funcionarios,
            bg="#9b59b6",
            fg="white",
            font=("Arial", 11, "bold"),
            padx=20,
            pady=5,
            cursor="hand2"
        )
        btn_listar.pack()
        
        # Área de listagem
        frame_lista = ttk.LabelFrame(self.frame_listar, text="Funcionários Cadastrados", padding=10)
        frame_lista.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.text_lista = scrolledtext.ScrolledText(
            frame_lista,
            height=20,
            font=("Courier", 10),
            wrap=tk.WORD
        )
        self.text_lista.pack(fill=tk.BOTH, expand=True)
        self.text_lista.config(state=tk.DISABLED)
    
    def cadastrar_funcionario(self):
        nome = self.entry_nome.get().strip().upper()
        cpf = self.entry_cpf.get().strip()
        salario_str = self.entry_salario.get().strip()
        setor = self.combo_setor.get()
        
        # Validações
        if not nome:
            messagebox.showerror("Erro", "Por favor, preencha o nome do funcionário.")
            return
        
        if not cpf:
            messagebox.showerror("Erro", "Por favor, preencha o CPF do funcionário.")
            return
        
        if not salario_str:
            messagebox.showerror("Erro", "Por favor, preencha o salário do funcionário.")
            return
        
        try:
            salario = float(salario_str)
            if salario <= 0:
                raise ValueError("Salário deve ser maior que zero")
        except ValueError:
            messagebox.showerror("Erro", "Por favor, digite um valor válido para o salário.")
            return
        
        if not setor:
            messagebox.showerror("Erro", "Por favor, selecione um setor.")
            return
        
        # Encontrar o setor correspondente
        setor_map = {
            "AÇOUGUE": (0, Acogueiro),
            "ESTOQUE": (1, Estoquista),
            "CAIXA": (2, Caixa),
            "GERÊNCIA": (3, Gerente)
        }
        
        try:
            setor_index, classe_funcionario = setor_map[setor]
            setor_obj = self.supermercado.setores[setor_index]
            
            # Criar funcionário
            funcionario = classe_funcionario(nome, cpf, salario)
            setor_obj.adicionarFuncionario(funcionario)
            
            # Mensagem de sucesso
            mensagem = f"Funcionário {nome} cadastrado com sucesso no setor de {setor}!\n"
            mensagem += f"CPF: {cpf}\n"
            mensagem += f"Salário Base: R$ {salario:.2f}\n"
            mensagem += f"Salário com Adicionais: R$ {funcionario.retornaPagamento():.2f}\n"
            
            self.text_mensagem.config(state=tk.NORMAL)
            self.text_mensagem.insert(tk.END, mensagem + "\n" + "-" * 50 + "\n")
            self.text_mensagem.config(state=tk.DISABLED)
            self.text_mensagem.see(tk.END)
            
            # Limpar campos
            self.entry_nome.delete(0, tk.END)
            self.entry_cpf.delete(0, tk.END)
            self.entry_salario.delete(0, tk.END)
            self.combo_setor.set("")
            
            messagebox.showinfo("Sucesso", f"Funcionário {nome} cadastrado com sucesso!")
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao cadastrar funcionário: {str(e)}")
    
    def calcular_folha_setor(self):
        setor_nome = self.combo_setor_folha.get()
        
        if not setor_nome:
            messagebox.showerror("Erro", "Por favor, selecione um setor.")
            return
        
        # Encontrar o setor
        setor_map = {
            "AÇOUGUE": 0,
            "ESTOQUE": 1,
            "CAIXA": 2,
            "GERÊNCIA": 3
        }
        
        try:
            setor_index = setor_map[setor_nome]
            setor_obj = self.supermercado.setores[setor_index]
            
            # Calcular folha
            resultado = f"--- Folha de Pagamento do Setor {setor_nome} ---\n\n"
            
            soma_total = 0
            if not setor_obj.funcionarios:
                resultado += "Nenhum funcionário cadastrado neste setor.\n"
            else:
                for func in setor_obj.funcionarios:
                    pagamento = func.retornaPagamento()
                    soma_total += pagamento
                    resultado += f"Funcionário: {func.nome}\n"
                    resultado += f"CPF: {func.cpf}\n"
                    resultado += f"Salário Base: R$ {func.salario:.2f}\n"
                    resultado += f"Salário com Adicionais: R$ {pagamento:.2f}\n"
                    resultado += "-" * 50 + "\n\n"
            
            resultado += f"\n{'=' * 50}\n"
            resultado += f"TOTAL DO SETOR: R$ {soma_total:.2f}\n"
            resultado += f"{'=' * 50}\n"
            
            self.text_folha_setor.config(state=tk.NORMAL)
            self.text_folha_setor.delete(1.0, tk.END)
            self.text_folha_setor.insert(tk.END, resultado)
            self.text_folha_setor.config(state=tk.DISABLED)
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao calcular folha: {str(e)}")
    
    def calcular_folha_total(self):
        try:
            resultado = f"Folha de Pagamento Total do Supermercado {self.supermercado.nome}\n"
            resultado += "=" * 60 + "\n\n"
            
            soma_total = 0
            
            for setor in self.supermercado.setores:
                resultado += f"\n--- Setor: {setor.nome} ---\n"
                
                if not setor.funcionarios:
                    resultado += "Nenhum funcionário cadastrado.\n"
                else:
                    soma_setor = 0
                    for func in setor.funcionarios:
                        pagamento = func.retornaPagamento()
                        soma_setor += pagamento
                        soma_total += pagamento
                        resultado += f"  {func.nome} - R$ {pagamento:.2f}\n"
                    resultado += f"  Subtotal do Setor: R$ {soma_setor:.2f}\n"
                resultado += "-" * 50 + "\n"
            
            resultado += f"\n{'=' * 60}\n"
            resultado += f"GASTO SALARIAL TOTAL: R$ {soma_total:.2f}\n"
            resultado += f"{'=' * 60}\n"
            
            self.text_folha_total.config(state=tk.NORMAL)
            self.text_folha_total.delete(1.0, tk.END)
            self.text_folha_total.insert(tk.END, resultado)
            self.text_folha_total.config(state=tk.DISABLED)
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao calcular folha total: {str(e)}")
    
    def listar_funcionarios(self):
        try:
            resultado = "LISTA DE FUNCIONÁRIOS CADASTRADOS\n"
            resultado += "=" * 60 + "\n\n"
            
            total_funcionarios = 0
            
            for setor in self.supermercado.setores:
                resultado += f"\n--- Setor: {setor.nome} ---\n"
                
                if not setor.funcionarios:
                    resultado += "Nenhum funcionário cadastrado.\n"
                else:
                    for i, func in enumerate(setor.funcionarios, 1):
                        total_funcionarios += 1
                        resultado += f"\n  [{i}] {func.nome}\n"
                        resultado += f"      CPF: {func.cpf}\n"
                        resultado += f"      Salário Base: R$ {func.salario:.2f}\n"
                        resultado += f"      Salário Total: R$ {func.retornaPagamento():.2f}\n"
                resultado += "-" * 50 + "\n"
            
            resultado += f"\n{'=' * 60}\n"
            resultado += f"TOTAL DE FUNCIONÁRIOS: {total_funcionarios}\n"
            resultado += f"{'=' * 60}\n"
            
            self.text_lista.config(state=tk.NORMAL)
            self.text_lista.delete(1.0, tk.END)
            self.text_lista.insert(tk.END, resultado)
            self.text_lista.config(state=tk.DISABLED)
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao listar funcionários: {str(e)}")


def main():
    root = tk.Tk()
    app = InterfaceSupermercado(root)
    root.mainloop()


if __name__ == "__main__":
    main()

