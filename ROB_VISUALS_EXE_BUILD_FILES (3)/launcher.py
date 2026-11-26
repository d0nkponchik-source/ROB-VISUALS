import tkinter as tk
from tkinter import messagebox
import webbrowser

APP_TITLE = "ROB VISUALS"
STEAM_GAME_ID = "4262460"  # Проверь App ID игры перед использованием.

BG = "#090909"
PANEL = "#171717"
RED = "#e32636"
WHITE = "#f4f4f4"
MUTED = "#a5a5a5"

class RobVisuals(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("760x500")
        self.minsize(650, 440)
        self.configure(bg=BG)
        self._build()

    def _build(self):
        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=28, pady=(24, 12))
        tk.Label(header, text="ROB", fg=WHITE, bg=BG,
                 font=("Segoe UI", 30, "bold")).pack(side="left")
        tk.Label(header, text=" VISUALS", fg=RED, bg=BG,
                 font=("Segoe UI", 30, "bold")).pack(side="left")
        tk.Label(self, text="COMMUNITY LAUNCHER • BETA",
                 fg=MUTED, bg=BG, font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=31)

        card = tk.Frame(self, bg=PANEL, highlightbackground="#333333",
                        highlightthickness=1)
        card.pack(fill="both", expand=True, padx=28, pady=22)

        tk.Label(card, text="WELCOME BACK", fg=RED, bg=PANEL,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w", padx=24, pady=(22, 4))
        tk.Label(card, text="Your ROB RUN companion",
                 fg=WHITE, bg=PANEL, font=("Segoe UI", 21, "bold")).pack(anchor="w", padx=24)
        tk.Label(card, text="A lightweight launcher for shortcuts and local profile notes.",
                 fg=MUTED, bg=PANEL, font=("Segoe UI", 10)).pack(anchor="w", padx=24, pady=(5, 20))

        self._button(card, "LAUNCH ROB RUN THROUGH STEAM", self.launch_game).pack(
            fill="x", padx=24, pady=6)
        self._button(card, "OPEN ROB VISUALS WEBSITE", self.open_site, secondary=True).pack(
            fill="x", padx=24, pady=6)

        note = ("NOTE: Graphics presets, stretch, crosshair overlays and skins are not applied "
                "to the game by this starter build. It does not modify game files, memory, DLLs "
                "or anti-cheat. Only supported game settings can be added when documented.")
        tk.Label(card, text=note, fg=MUTED, bg=PANEL, justify="left",
                 wraplength=650, font=("Segoe UI", 9)).pack(anchor="w", padx=24, pady=(22, 10))

        tk.Label(self, text="ROB VISUALS • UNOFFICIAL COMMUNITY PROJECT",
                 fg="#666666", bg=BG, font=("Segoe UI", 8)).pack(pady=(0, 14))

    def _button(self, parent, text, command, secondary=False):
        b = tk.Button(parent, text=text, command=command,
                      bg="#242424" if secondary else RED,
                      fg=WHITE, activebackground="#b91d2b",
                      activeforeground=WHITE, relief="flat", bd=0,
                      font=("Segoe UI", 10, "bold"), cursor="hand2",
                      padx=14, pady=13)
        return b

    def launch_game(self):
        try:
            webbrowser.open(f"steam://run/{STEAM_GAME_ID}")
        except Exception as e:
            messagebox.showerror("Steam launch failed", str(e))

    def open_site(self):
        webbrowser.open("https://monumental-caramel-f72449.netlify.app/")

if __name__ == "__main__":
    RobVisuals().mainloop()
