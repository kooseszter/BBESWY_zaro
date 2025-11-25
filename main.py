import tkinter as tk
from tkinter import messagebox
import macska_seged
import display_KE

def main():
    root = tk.Tk()
    app = display_KE.CatAppKE(root)
    root.mainloop()

if __name__ == "__main__":
    main()
