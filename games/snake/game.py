
import customtkinter as ctk
import tkinter as tk

from games.snake.logic import SnakeGame


class SnakeScreen(ctk.CTkFrame):

    def __init__(self, master, on_back):
        super().__init__(master)

        self.on_back = on_back

        self.cell_size = 20
        self.columns = 30
        self.rows = 20

        self.width = self.columns * self.cell_size
        self.height = self.rows * self.cell_size

        self.game = SnakeGame(
            self.columns,
            self.rows
        )

        self.after_id = None

        self.create_widgets()
        self.draw_game()

        # Controles do teclado
        self.canvas.bind(
            "<Up>",
            lambda event: self.change_direction((0, -1))
        )
        self.canvas.bind(
            "<Down>",
            lambda event: self.change_direction((0, 1))
        )
        self.canvas.bind(
            "<Left>",
            lambda event: self.change_direction((-1, 0))
        )
        self.canvas.bind(
            "<Right>",
            lambda event: self.change_direction((1, 0))
        )

        self.canvas.focus_set()

        self.start_game()

    def create_widgets(self):

        title = ctk.CTkLabel(
            self,
            text="JOGO DA COBRINHA",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=(20, 5))

        self.score_label = ctk.CTkLabel(
            self,
            text="Pontuação: 0",
            font=("Arial", 18)
        )
        self.score_label.pack(pady=10)

        self.canvas = tk.Canvas(
            self,
            width=self.width,
            height=self.height,
            bg="#172017",
            highlightthickness=0,
            takefocus=True
        )
        self.canvas.pack(pady=10)

        restart_button = ctk.CTkButton(
            self,
            text="REINICIAR",
            command=self.restart_game
        )
        restart_button.pack(pady=5)

        back_button = ctk.CTkButton(
            self,
            text="VOLTAR AO MENU",
            command=self.on_back,
            fg_color="#555555",
            hover_color="#444444"
        )
        back_button.pack(pady=5)

    def change_direction(self, direction):
        self.game.change_direction(direction)

    def start_game(self):

        if self.after_id is None:
            self.game_loop()

    def game_loop(self):

        self.after_id = None

        if self.game.game_over:
            self.draw_game()
            self.show_game_over()
            return

        self.game.move()

        self.draw_game()

        if self.game.game_over:
            self.show_game_over()
            return

        self.after_id = self.after(
            120,
            self.game_loop
        )

    def draw_game(self):

        self.canvas.delete("all")

        # Desenha a comida
        food_x, food_y = self.game.food

        margin = 3

        self.canvas.create_oval(
            food_x * self.cell_size + margin,
            food_y * self.cell_size + margin,
            (food_x + 1) * self.cell_size - margin,
            (food_y + 1) * self.cell_size - margin,
            fill="#ef4444",
            outline=""
        )

        # Desenha a cobra
        for index, (x, y) in enumerate(self.game.snake):

            color = (
                "#86efac"
                if index == 0
                else "#22c55e"
            )

            self.canvas.create_rectangle(
                x * self.cell_size + 1,
                y * self.cell_size + 1,
                (x + 1) * self.cell_size - 1,
                (y + 1) * self.cell_size - 1,
                fill=color,
                outline=""
            )

        self.score_label.configure(
            text=f"Pontuação: {self.game.score}"
        )

    def show_game_over(self):

        message = (
            "VOCÊ VENCEU!"
            if self.game.won
            else "GAME OVER"
        )

        self.canvas.create_text(
            self.width // 2,
            self.height // 2,
            text=message,
            fill="white",
            font=("Arial", 30, "bold")
        )

    def restart_game(self):

        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None

        self.game.reset()

        self.draw_game()
        self.canvas.focus_set()

        self.start_game()

    def destroy(self):

        # Cancela o ciclo do jogo antes de fechar a tela
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None

        super().destroy()
