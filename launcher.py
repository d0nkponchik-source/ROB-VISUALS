
import tkinter as tk
import webbrowser

BG = "#090909"
RED = "#e32636"
WHITE = "#ffffff"

app = tk.Tk()
app.title("ROB VISUALS")
app.geometry("760x500")
app.configure(bg=BG)
app.resizable(False, False)

tk.Label(app, text="ROB VISUALS", bg=BG, fg=RED,
         font=("Segoe UI", 32, "bold")).pack(pady=(45, 8))

tk.Label(app, text="COMMUNITY GAME LAUNCHER",
         bg=BG, fg=WHITE, font=("Segoe UI", 12)).pack(pady=8)

def make_button(text, command):
    tk.Button(app, text=text, command=command,
              bg=RED, fg=WHITE, activebackground="#aa1525",
              activeforeground=WHITE, relief="flat",
              font=("Segoe UI", 12, "bold"),
              width=32, pady=13, cursor="hand2").pack(pady=12)

make_button("LAUNCH ROB RUN", lambda: webbrowser.open("steam://run/4262460"))
make_button("OPEN WEBSITE", lambda: webbrowser.open(
    "https://monumental-caramel-f72449.netlify.app/"))

tk.Label(app, text="ROB VISUALS BETA",
         bg=BG, fg="#888888", font=("Segoe UI", 9)).pack(side="bottom", pady=25)

app.mainloop()
