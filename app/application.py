
import customtkinter as ctk

from screens.home import HomeScreen
from games.snake.game import SnakeScreen


class Application(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Central de Jogos")
        self.geometry("1000x700")
        self.minsize(800, 600)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.current_screen = None

        self.show_home()

    def change_screen(self, screen_class, **kwargs):

        if self.current_screen is not None:
            self.current_screen.destroy()

        self.current_screen = screen_class(
            self,
            **kwargs
        )

        self.current_screen.pack(
            fill="both",
            expand=True
        )

    def show_home(self):

        self.change_screen(
            HomeScreen,
            on_play_snake=self.show_snake
        )

    def show_snake(self):

        self.change_screen(
            SnakeScreen,
            on_back=self.show_home
        )
