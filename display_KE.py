import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageSequence
import macska_seged

class CatAppKE:
    def __init__(self, root):
        self.root = root
        self.root.title(" Virtuális Cicapanzió ")
        self.root.geometry("420x550")
        self.root.configure(bg="#ffb6c1")
        self.cats = macska_seged.load_cats()
        self.name_var = tk.StringVar()
        self.age_var = tk.StringVar()
        self.breed_var = tk.StringVar()
        self.gender_var = tk.StringVar(value="fiú")

        self.anim_frames = []
        self.current_frame = 0
        self.anim_running = False

        self.create_widgets_KE()

    def create_widgets_KE(self):
        label_style = {"bg": "#ffb6c1", "fg": "#660033", "font": ("Arial", 10, "bold")}
        entry_style = {"bg": "#ffe6f2", "fg": "#660033", "relief": "flat", "justify": "center"}

        tk.Label(self.root, text="Cica neve:", **label_style).pack()
        tk.Entry(self.root, textvariable=self.name_var, **entry_style).pack()

        tk.Label(self.root, text="Életkora:", **label_style).pack()
        tk.Entry(self.root, textvariable=self.age_var, **entry_style).pack()

        tk.Label(self.root, text="Fajtája:", **label_style).pack()
        tk.Entry(self.root, textvariable=self.breed_var, **entry_style).pack()

        tk.Label(self.root, text="Neme:", **label_style).pack()
        gender_menu = tk.OptionMenu(self.root, self.gender_var, "fiú", "lány")
        gender_menu.config(bg="#ff66b2", fg="white", activebackground="#ff99cc", relief="flat", width=10)
        gender_menu.pack(pady=3)

        button_style = {
            "bg": "#ff66b2",
            "fg": "white",
            "activebackground": "#ff99cc",
            "activeforeground": "white",
            "font": ("Arial", 10, "bold"),
            "relief": "flat",
            "width": 20,
            "height": 1,
        }

        tk.Button(self.root, text="Cica felvétele", command=self.add_cat_KE, **button_style).pack(pady=3)
        tk.Button(self.root, text="Cica eltávolítása", command=self.remove_cat_KE, **button_style).pack(pady=3)
        tk.Button(self.root, text="Lakók frissítése", command=self.show_cats_KE, **button_style).pack(pady=3)
        tk.Button(self.root, text="Kilépés", command=self.root.destroy, **button_style).pack(pady=8)

        self.listbox = tk.Listbox(
            self.root,
            width=40,
            height=8,
            bg="#ffe6f2",
            fg="#660033",
            highlightbackground="#ff99cc",
            highlightthickness=2,
            font=("Arial", 10),
            selectbackground="#ff80bf",
            selectforeground="white",
        )
        self.listbox.pack(pady=10)

        self.anim_container = tk.Frame(self.root, width=360, height=120, bg="#ffb6c1")
        self.anim_container.pack(pady=5)
        self.anim_container.pack_propagate(False)
        self.cat_label = tk.Label(self.anim_container, bg="#ffb6c1")
        self.cat_label.pack(expand=True)

        self.load_and_resize_gif("cat_anim.gif", target_max_width=220)
        self.show_cats_KE()
        self.check_cat_animation_KE()

    def load_and_resize_gif(self, filename, target_max_width=220):
        self.anim_frames.clear()
        try:
            im = Image.open(filename)
        except Exception:
            return
        available_width = min(target_max_width, max(100, self.root.winfo_width() - 40))
        scale_w = available_width
        for frame in ImageSequence.Iterator(im):
            frame = frame.convert("RGBA")
            w, h = frame.size
            ratio = w / h if h else 1
            new_w = scale_w
            new_h = int(new_w / ratio)
            resized = frame.resize((new_w, new_h), Image.LANCZOS)
            tkimg = ImageTk.PhotoImage(resized)
            self.anim_frames.append(tkimg)
        self.current_frame = 0

    def animate_cat_KE(self):
        if not self.anim_running or not self.anim_frames:
            return
        frame = self.anim_frames[self.current_frame]
        self.cat_label.config(image=frame)
        self.current_frame = (self.current_frame + 1) % len(self.anim_frames)
        self.root.after(140, self.animate_cat_KE)

    def check_cat_animation_KE(self):
        if self.cats:
            self.anim_container.pack(pady=5)
            if not self.anim_running and self.anim_frames:
                self.anim_running = True
                self.animate_cat_KE()
        else:
            self.anim_running = False
            self.anim_container.pack_forget()

    def add_cat_KE(self):
        n, a, b, g = self.name_var.get(), self.age_var.get(), self.breed_var.get(), self.gender_var.get()
        if not n or not a or not b:
            messagebox.showwarning("Hiba", "Kérlek, tölts ki minden mezőt!")
            return
        macska_seged.add_cat(self.cats, n, a, b, g)
        self.cats = macska_seged.load_cats()
        self.show_cats_KE()
        self.clear_fields_KE()
        self.check_cat_animation_KE()
        messagebox.showinfo("Nagyszerű", f"{n} bekerült a cicapanzióba!")

    def remove_cat_KE(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Figyelemeztetés", "Válassz ki egy cicát a listából!")
            return
        name = self.listbox.get(selected[0]).split(" - ")[0]
        self.cats = macska_seged.remove_cat(self.cats, name)
        self.show_cats_KE()
        self.check_cat_animation_KE()
        messagebox.showinfo("Cica eltávolítva", f"{name} elhagyta a panziót.")

    def show_cats_KE(self):
        self.listbox.delete(0, tk.END)
        for c in self.cats:
            self.listbox.insert(tk.END, f"{c['name']} - {c['age']} éves - {c['breed']} - {c['gender']}")

    def clear_fields_KE(self):
        self.name_var.set("")
        self.age_var.set("")
        self.breed_var.set("")
        self.gender_var.set("fiú")
