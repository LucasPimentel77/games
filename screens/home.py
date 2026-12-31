
import customtkinter as ctk


class HomeScreen(ctk.CTkFrame):

    def __init__(self, master, on_play_snake):
        super().__init__(master)

        self.on_play_snake = on_play_snake

        self.create_widgets()

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="CENTRAL DE JOGOS",
            font=("Arial", 32, "bold")
        )
        title.pack(pady=(100, 20))

        subtitle = ctk.CTkLabel(
            self,
            text="Escolha seu próximo desafio!",
            font=("Arial", 16)
        )
        subtitle.pack(pady=10)

        snake_button = ctk.CTkButton(
            self,
            text="JOGO DA COBRINHA",
            width=250,
            height=50,
            font=("Arial", 16, "bold"),
            command=self.on_play_snake
        )
        snake_button.pack(pady=30)
