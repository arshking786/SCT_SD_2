import tkinter as tk
from tkinter import ttk, messagebox
import random

class GuessingGameApp:
    def __init__(self, master):
        self.master = master
        master.title("Guessing Game - Task 02")
        
        master.attributes('-fullscreen', True)
        
        self.primary_color = "#3498DB"
        self.secondary_color = "#A43B3B"
        self.bg_color = "#ECF0F1"
        self.text_color = "#2C3E50"
        
        self.title_font = ('Arial', 30, 'bold')
        self.label_font = ('Arial', 20)
        self.input_font = ('Arial', 24)
        self.button_font = ('Arial', 21, 'bold')
        self.feedback_font = ('Arial', 30, 'bold')
        
        self.secret_number = 0
        self.guess_count = 0
        self.is_game_active = False

        self.guess_input = tk.StringVar()
        self.feedback_text = tk.StringVar(value="Click 'New Game' to start!")
        self.count_text = tk.StringVar(value="")

        self.apply_styles()
        self.create_widgets()
        self.reset_game()

    def apply_styles(self):
        self.master.configure(bg=self.bg_color)
        
        self.style = ttk.Style()
        self.style.theme_use('alt') 

        self.style.configure('.', background=self.bg_color, foreground=self.text_color, font=self.label_font)
        self.style.configure('TFrame', background=self.bg_color)
        self.style.configure('TLabel', background=self.bg_color, foreground=self.text_color, font=self.label_font)
        
        self.style.configure('TEntry', fieldbackground='white', foreground=self.text_color, font=self.input_font, padding=15, relief="solid")
        
        self.style.configure('TButton', background=self.secondary_color, foreground='white', 
                             font=self.button_font, borderwidth=0, relief="flat", padding=[30, 15])
        self.style.map('TButton',
                       background=[('active', '#27AE60')], 
                       foreground=[('active', 'white')])

        self.style.configure('Feedback.TLabel', font=self.feedback_font, foreground=self.primary_color,
                             background=self.bg_color)
        
        self.style.configure('Exit.TButton', background='#E74C3C', foreground='white', font=('Arial', 14, 'bold'), padding=[10, 7])
        self.style.map('Exit.TButton', background=[('active', '#C0392B')])

    def create_widgets(self):
        main_frame = ttk.Frame(self.master, padding="60 60 60 60")
        
        self.master.grid_rowconfigure(0, weight=1)
        self.master.grid_columnconfigure(0, weight=1)
        main_frame.grid(row=0, column=0, sticky='nsew')
        
        title_label = ttk.Label(main_frame, text="❓ GUESS THE NUMBER GAME ❓", 
                                font=self.title_font, foreground=self.primary_color)
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 40))

        new_game_button = ttk.Button(main_frame, text="✨ NEW GAME (1-100)", command=self.reset_game, width=25)
        new_game_button.grid(row=1, column=0, columnspan=3, pady=20, sticky='ew')
        
        input_label = ttk.Label(main_frame, text="Enter Your Guess:", font=self.label_font)
        input_label.grid(row=2, column=0, padx=20, pady=25, sticky='w')

        self.input_entry = ttk.Entry(main_frame, textvariable=self.guess_input, width=10, justify='center')
        self.input_entry.grid(row=2, column=1, padx=20, pady=25, sticky='ew')
        
        submit_button = ttk.Button(main_frame, text="SUBMIT", command=self.check_guess, width=15)
        submit_button.grid(row=2, column=2, padx=20, pady=25, sticky='ew')
        
        self.master.bind('<Return>', lambda event: self.check_guess())

        feedback_display = ttk.Label(main_frame, textvariable=self.feedback_text, style='Feedback.TLabel', anchor='center')
        feedback_display.grid(row=3, column=0, columnspan=3, pady=(30, 10), sticky='ew')

        count_display = ttk.Label(main_frame, textvariable=self.count_text, font=self.label_font, foreground=self.text_color, anchor='center')
        count_display.grid(row=4, column=0, columnspan=3, pady=(10, 40), sticky='ew')
        
        exit_button = ttk.Button(main_frame, text="EXIT APPLICATION", command=self.master.destroy, 
                                 style='Exit.TButton', width=17) 
        exit_button.grid(row=5, column=0, columnspan=3, pady=40)

        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_columnconfigure(1, weight=1)
        main_frame.grid_columnconfigure(2, weight=1)

    def reset_game(self):
        self.secret_number = random.randint(1, 100)
        self.guess_count = 0
        self.is_game_active = True
        
        self.feedback_text.set("I have picked a new number between 1 and 100. Guess it!")
        self.count_text.set(f"Guesses: {self.guess_count}")
        self.guess_input.set("")
        self.input_entry.focus_set()

    def check_guess(self):
        if not self.is_game_active:
            messagebox.showinfo("Game Over", "Please start a New Game first!", parent=self.master)
            return

        guess_str = self.guess_input.get()
        try:
            guess = int(guess_str)
            if not 1 <= guess <= 100:
                 self.feedback_text.set("❌ Please guess a number between 1 and 100.")
                 return
        except ValueError:
            self.feedback_text.set("❌ Invalid Input. Please enter a whole number.")
            return

        self.guess_count += 1
        self.count_text.set(f"Guesses: {self.guess_count}")
        self.guess_input.set("")
        self.input_entry.focus_set()

        if guess < self.secret_number:
            self.feedback_text.set("⬇️ Too Low! Try a bigger number.")
        elif guess > self.secret_number:
            self.feedback_text.set("⬆️ Too High! Try a smaller number.")
        else:
            self.feedback_text.set(f"🥳 CORRECT! The number was {self.secret_number}!")
            messagebox.showinfo("You Won!", f"You guessed the number in {self.guess_count} attempts!", parent=self.master)
            self.is_game_active = False

if __name__ == "__main__":
    root = tk.Tk()
    app = GuessingGameApp(root)
    root.mainloop()