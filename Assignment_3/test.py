import customtkinter as ctk
import tkinter.ttk as ttk

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Grid with Lines")
        self.geometry("400x300")

        # Configure grid for expansion
        self.grid_columnconfigure((0, 2, 4), weight=1)
        self.grid_rowconfigure((0, 2, 4), weight=1)

        # Place widgets in alternating rows/columns
        ctk.CTkButton(self, text="Button 1").grid(row=0, column=0, padx=5, pady=5, sticky="nsew")
        ctk.CTkButton(self, text="Button 2").grid(row=0, column=2, padx=5, pady=5, sticky="nsew")
        ctk.CTkButton(self, text="Button 3").grid(row=2, column=0, padx=5, pady=5, sticky="nsew")
        ctk.CTkButton(self, text="Button 4").grid(row=2, column=2, padx=5, pady=5, sticky="nsew")

        # Add horizontal separators
        ttk.Separator(self, orient="horizontal").grid(row=1, column=0, columnspan=3, sticky="ew")
        # Add vertical separators
        ttk.Separator(self, orient="vertical").grid(row=0, column=1, rowspan=3, sticky="ns")

if __name__ == "__main__":
    app = App()
    app.mainloop()