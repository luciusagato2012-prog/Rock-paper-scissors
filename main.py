import tkinter as tk
from tkinter import messagebox
import random
class RockPaperScissors(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rock Paper Scissors - Best of 3")
        self.geometry("600x500")
        self.resizable(False, False)

        self.choices = ["Rock", "Paper", "Scissors"]
        self.player_score = 0
        self.enemy_score = 0

        self.create_widgets()

    def create_widgets(self):
        self.title_label = tk.Label(self, text="Rock Paper Scissors",
                                    font=("Arial", 24, "bold"))
        self.title_label.pack(pady=20)

        self.status_label = tk.Label(self, text="Choose your move!",
                                    font=("Arial", 16))
        self.status_label.pack(pady=10)

        self.result_label = tk.Label(self, text="",
                                    font=("Arial", 14))
        self.result_label.pack(pady=10)

        self.button_frame = tk.Frame(self)
        self.button_frame.pack(pady=20)

        self.buttons = []

        for choice in self.choices:
            btn = tk.Button(self.button_frame, text=choice,
                            font=("Arial", 14),
                            width=10,
                            command=lambda c=choice: self.player_choice(c))
            btn.pack(side="left", padx=10)
            self.buttons.append(btn)

        self.score_label = tk.Label(self,
                                    text="Player: 0 | Enemy: 0",
                                    font=("Arial", 14))
        self.score_label.pack(pady=20)

    def player_choice(self, choice):
        self.disable_buttons()
        self.status_label.config(text="Enemy is thinking...")
        self.result_label.config(text=f"You chose: {choice}")

        self.after(1200, lambda: self.enemy_turn(choice))

    def enemy_turn(self, player_choice):
        enemy_choice  =random.choice(self.choices)

        result = self.check_winner(player_choice, enemy_choice)

        self.result_label.config(
            text=f"You: {player_choice} | Enemy: {enemy_choice}"
        )
        self.status_label.config(text=result)

        self.score_label.config(
            text=f"Player: {self.player_score} | Enemy: {self.enemy_score}"
        )

        if self.player_score == 2 or self.enemy_score == 2:
            self.after(1000, self.end_game)
        else:
            self.enable_buttons()

    def check_winner(self, player, enemy):
            if player == enemy:
                return "Draw!"
            if (player == "Rock" and enemy == "Scissors") or \
               (player == "Paper" and enemy == "Rock") or \
               (player == "Scissors" and enemy == "Paper"):
                self.player_score += 1
                return "You win this round!"
            else:
                self.enemy_score += 1
                return "Enemy wins this round!"
            
    def disable_buttons(self):
            for btn in self.buttons:
                btn.config(state="disabled")
    def enable_buttons(self):
            for btn in self.buttons:
                btn.config(state="normal")

    def end_game(self):
        if self.player_score > self.enemy_score:
              winner_text = "You win this game!"
        else:
              winner_text = "Enemy wins this game!"

        self.status_label.config(text=winner_text)

        messagebox.showinfo("Game over", winner_text)

        self.reset_game()

    def reset_game(self):
         self.player_score = 0
         self.enemy_score = 0

         self.score_label.config(text="Player: 0 | Enemy: 0")
         self.status_label.config(text="Choose your move!")
         self.result_label.config(text="")

         self.enable_buttons()


if __name__ == "__main__":
     app = RockPaperScissors()
     app.mainloop()