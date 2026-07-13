import customtkinter as ctk

# Configurações visuais do CustomTkinter
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

# ==========================================
# 1. CLASSE MODELO: TAREFA
# ==========================================
class Tarefa:
    def __init__(self, id_tarefa, titulo):
        self.id = id_tarefa
        self.titulo = titulo
        self.concluida = False


# ==========================================
# 2. CLASSE DE LÓGICA: GERENCIADOR DE TAREFAS
# ==========================================
class GerenciadorTarefas:
    def __init__(self):
        self.tarefas = []
        self.contador_id = 1

    def adicionar_tarefa(self, titulo):
        if titulo.strip():
            nova_tarefa = Tarefa(self.contador_id, titulo.strip())
            self.tarefas.append(nova_tarefa)
            self.contador_id += 1
            return True
        return False

    def alternar_status(self, id_tarefa):
        for tarefa in self.tarefas:
            if tarefa.id == id_tarefa:
                tarefa.concluida = not tarefa.concluida
                break

    def editar_tarefa(self, id_tarefa, novo_titulo):
        for tarefa in self.tarefas:
            if tarefa.id == id_tarefa and novo_titulo.strip():
                tarefa.titulo = novo_titulo.strip()
                break

    def remover_tarefa(self, id_tarefa):
        self.tarefas = [t for t in self.tarefas if t.id != id_tarefa]


# ==========================================
# 3. CLASSE DE FRONT-END: INTERFACE GRÁFICA
# ==========================================
class AppTodo(ctk.CTk):
    def __init__(self, gerenciador):
        super().__init__()
        
        # Injeta o gerenciador de lógica dentro do Front-End
        self.gerenciador = gerenciador

        # Configurações da Janela
        self.title("Lista de Tarefas Editável")
        self.geometry("500x600")
        self.resizable(False, False)

        # Título Principal
        self.lbl_titulo = ctk.CTkLabel(self, text="Minhas Tarefas", font=ctk.CTkFont(size=24, weight="bold"))
        self.lbl_titulo.pack(pady=15)

        # --- ÁREA DE ENTRADA (Adicionar Nova Tarefa) ---
        self.frame_entrada = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_entrada.pack(pady=10, padx=20, fill="x")

        self.input_tarefa = ctk.CTkEntry(self.frame_entrada, placeholder_text="O que precisa ser feito?")
        self.input_tarefa.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.btn_adicionar = ctk.CTkButton(self.frame_entrada, text="Adicionar", width=100, command=self.acao_adicionar)
        self.btn_adicionar.pack(side="right")

        # --- ÁREA DE SCROLL (Onde as tarefas aparecem) ---
        self.scroll_tarefas = ctk.CTkScrollableFrame(self, label_text="Lista de Afazeres")
        self.scroll_tarefas.pack(pady=15, padx=20, fill="both", expand=True)

        # Atualiza a tela pela primeira vez
        self.atualizar_lista_na_tela()

    # --- MÉTODOS DE AÇÃO VISUAL ---

    def acao_adicionar(self):
        texto = self.input_tarefa.get()
        if self.gerenciador.add_tarefa(texto) if hasattr(self.gerenciador, 'add_tarefa') else self.gerenciador.adicionar_tarefa(texto):
            self.input_tarefa.delete(0, "end")
            self.atualizar_lista_na_tela()

    def acao_alternar(self, id_tarefa):
        self.gerenciador.alternar_status(id_tarefa)
        self.atualizar_lista_na_tela()

    def acao_remover(self, id_tarefa):
        self.gerenciador.remover_tarefa(id_tarefa)
        self.atualizar_lista_na_tela()

    def acao_abrir_edicao(self, id_tarefa, titulo_atual):
        """Abre uma pequena janela (Dialog) nativa do CustomTkinter para editar o texto."""
        dialog = ctk.CTkInputDialog(text="Altere o nome da tarefa:", title="Editar Tarefa")
        # Preenche o input do dialog (gambiarra necessária no CTk para focar o texto atual)
        novo_texto = dialog.get_input()
        
        if novo_texto:
            self.gerenciador.editar_tarefa(id_tarefa, novo_texto)
            self.atualizar_lista_na_tela()

    def atualizar_lista_na_tela(self):
        """Limpa o frame de scroll e recria os componentes com base nos dados atuais do gerenciador."""
        # Limpa todos os widgets antigos de dentro do frame de scroll
        for widget in self.scroll_tarefas.winfo_children():
            # Evita apagar a label de título nativa do ScrollableFrame
            if isinstance(widget, ctk.CTkLabel) and widget.cget("text") == "Lista de Afazeres":
                continue
            widget.destroy()

        # Desenha as tarefas atuais
        for tarefa in self.gerenciador.tarefas:
            # Cria um sub-frame para segurar a linha da tarefa
            frame_linha = ctk.CTkFrame(self.scroll_tarefas, fg_color="transparent")
            frame_linha.pack(fill="x", pady=5, padx=5)

            # 1. Checkbox para concluir
            var_check = ctk.BooleanVar(value=tarefa.concluida)
            check = ctk.CTkCheckBox(
                frame_linha, 
                text=tarefa.titulo, 
                variable=var_check,
                font=ctk.CTkFont(family="Arial", size=14, overstrike=tarefa.concluida), # <- Repare nesta vírgula aqui no final!
                command=lambda t_id=tarefa.id: self.acao_alternar(t_id)
            )
            check.pack(side="left", fill="x", expand=True)

            # 2. Botão de Editar
            btn_editar = ctk.CTkButton(
                frame_linha, 
                text="✏️", 
                width=35, 
                fg_color="orange", 
                hover_color="#d68200",
                command=lambda t_id=tarefa.id, t_tit=tarefa.titulo: self.acao_abrir_edicao(t_id, t_tit)
            )
            btn_editar.pack(side="right", padx=5)

            # 3. Botão de Excluir
            btn_deletar = ctk.CTkButton(
                frame_linha, 
                text="🗑️", 
                width=35, 
                fg_color="red", 
                hover_color="#b30000",
                command=lambda t_id=tarefa.id: self.acao_remover(t_id)
            )
            btn_deletar.pack(side="right")


# ==========================================
# INICIALIZAÇÃO DO PROGRAMA
# ==========================================
if __name__ == "__main__":
    # Instancia a lógica separadamente
    meu_gerenciador = GerenciadorTarefas()
    
    # Passa o gerenciador de dados como argumento para dentro da Interface Gráfica
    app = AppTodo(meu_gerenciador)
    app.mainloop()