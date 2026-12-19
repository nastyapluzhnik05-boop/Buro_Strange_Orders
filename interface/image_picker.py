import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser

from PIL import ImageTk, ImageOps

from image_search.pixabay import load_image_from_memory


class ImagePicker:

    def __init__(self, parent, results, on_select):

        self.on_select = on_select
        self.results = results
        self.photos = []

        self.window = tk.Toplevel(parent)
        self.window.title("Выбор изображения")
        self.window.geometry("750x550")
        self.window.configure(bg="#20232D")

        tk.Label(
            self.window,
            text="ВЫБЕРИТЕ ИЗОБРАЖЕНИЕ",
            font=("Arial", 15, "bold"),
            fg="#E7C77A",
            bg="#20232D"
        ).pack(pady=15)

        if not results:
            tk.Label(
                self.window,
                text="Подходящие изображения не найдены.",
                fg="white",
                bg="#20232D"
            ).pack(pady=20)
            return

        container = tk.Frame(
            self.window,
            bg="#20232D"
        )
        container.pack(fill="both", expand=True)

        for index, item in enumerate(results):

            try:
                from image_search.pixabay import load_image_from_memory

                preview = load_image_from_memory(
                    item["preview_url"]
                )

                preview = ImageOps.contain(
                    preview,
                    (150, 130)
                )

                photo = ImageTk.PhotoImage(preview)
                self.photos.append(photo)

                card = tk.Frame(
                    container,
                    bg="#303543",
                    padx=8,
                    pady=8
                )

                card.grid(
                    row=index // 3,
                    column=index % 3,
                    padx=10,
                    pady=10
                )

                tk.Label(
                    card,
                    image=photo,
                    bg="#303543"
                ).pack()

                tk.Label(
                    card,
                    text=f"Pixabay · {item['author']}",
                    fg="white",
                    bg="#303543",
                    wraplength=150
                ).pack(pady=5)

                tk.Button(
                    card,
                    text="Выбрать",
                    command=lambda selected=item: self.select_image(selected)
                ).pack(fill="x")

                tk.Button(
                    card,
                    text="Источник",
                    command=lambda link=item["page_url"]: webbrowser.open(link)
                ).pack(fill="x", pady=(4, 0))

            except Exception as error:
                print("Ошибка загрузки превью:", error)

        self.window.grab_set()

    def select_image(self, item):

        try:
            image = load_image_from_memory(
                item["image_url"]
            )

            self.on_select(image, item)

            self.window.destroy()

        except Exception as error:
            messagebox.showerror(
                "Ошибка",
                f"Не удалось загрузить изображение:\n{error}"
            )