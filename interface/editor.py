import tkinter as tk
from tkinter import ttk, colorchooser, filedialog, messagebox
from PIL import Image, ImageTk, ImageOps
import tkinter.font as tkfont


class PosterEditor:

    def __init__(self, root, poster_data):

        self.root = root
        self.poster_data = poster_data

        self.window = tk.Toplevel(root)
        self.window.title("Бюро странных заказов - Редактор")
        self.window.geometry("1250x760")
        self.window.configure(bg="#171A23")
        self.window.minsize(1050, 680)

        self.poster_width = 420
        self.poster_height = 560

        self.bg_color = "#222B36"
        self.title_color = "#E7C77A"
        self.text_color = "#FFFFFF"

        self.background_image = None
        self.background_photo = None

        self.positions = {
            "top": [210, 65],
            "title": [210, 160],
            "description": [210, 250],
            "date": [210, 365],
            "time": [210, 410],
            "place": [210, 480]
        }

        self.font_family = tk.StringVar(value="Arial")
        self.font_size = tk.IntVar(value=27)

        self.title_var = tk.StringVar(
            value=poster_data["title"]
        )

        self.description_var = tk.StringVar(
            value=poster_data["description"]
        )

        self.date_var = tk.StringVar(
            value=poster_data["date"]
        )

        self.time_var = tk.StringVar(
            value=poster_data["time"]
        )

        self.place_var = tk.StringVar(
            value=poster_data["place"]
        )

        self.create_interface()
        self.bind_text_changes()

    def create_interface(self):

        self.panel = tk.Frame(
            self.window,
            bg="#20232D",
            width=340
        )

        self.panel.pack(
            side="left",
            fill="y"
        )

        self.panel.pack_propagate(False)

        tk.Label(
            self.panel,
            text="БЮРО СТРАННЫХ ЗАКАЗОВ",
            bg="#20232D",
            fg="#E7C77A",
            font=("Arial", 15, "bold")
        ).pack(pady=(22, 5))

        tk.Label(
            self.panel,
            text="РЕДАКТОР АФИШ",
            bg="#20232D",
            fg="#A5A8B3",
            font=("Arial", 10)
        ).pack(pady=(0, 20))

        self.add_section("ТЕКСТ И ИНФОРМАЦИЯ")

        self.add_field("Заголовок", self.title_var)
        self.add_field("Описание", self.description_var)
        self.add_field("Дата", self.date_var)
        self.add_field("Время", self.time_var)
        self.add_field("Место", self.place_var)

        self.add_section("ОФОРМЛЕНИЕ")

        self.add_button(
            "Цвет фона",
            self.choose_background_color
        )

        self.add_button(
            "Загрузить фотографию",
            self.choose_background_image
        )

        self.add_button(
            "Цвет заголовка",
            self.choose_title_color
        )

        self.add_button(
            "Цвет основного текста",
            self.choose_text_color
        )

        self.add_section("ТИПОГРАФИКА")

        tk.Label(
            self.panel,
            text="Семейство шрифта",
            bg="#20232D",
            fg="white",
            anchor="w"
        ).pack(fill="x", padx=20, pady=(5, 3))

        fonts = sorted(set(tkfont.families(self.window)))

        self.font_box = ttk.Combobox(
            self.panel,
            textvariable=self.font_family,
            values=fonts,
            state="readonly"
        )

        self.font_box.pack(
            fill="x",
            padx=20,
            pady=3
        )

        self.font_box.bind(
            "<<ComboboxSelected>>",
            lambda event: self.update_preview()
        )

        tk.Label(
            self.panel,
            text="Размер заголовка",
            bg="#20232D",
            fg="white",
            anchor="w"
        ).pack(fill="x", padx=20, pady=(10, 3))

        size_box = tk.Spinbox(
            self.panel,
            from_=14,
            to=60,
            textvariable=self.font_size,
            command=self.update_preview,
            bg="#343947",
            fg="white",
            buttonbackground="#454B5A"
        )

        size_box.pack(
            fill="x",
            padx=20
        )

        self.font_size.trace_add(
            "write",
            lambda *args: self.update_preview()
        )

        self.font_box.set("Arial")

        self.add_button(
            "Сбросить расположение",
            self.reset_positions
        )

        self.preview_area = tk.Frame(
            self.window,
            bg="#171A23"
        )

        self.preview_area.pack(
            side="right",
            fill="both",
            expand=True
        )

        tk.Label(
            self.preview_area,
            text="ПРЕДПРОСМОТР АФИШИ",
            bg="#171A23",
            fg="white",
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        self.canvas = tk.Canvas(
            self.preview_area,
            width=self.poster_width,
            height=self.poster_height,
            bg=self.bg_color,
            highlightthickness=1,
            highlightbackground="#454B5A"
        )

        self.canvas.pack(pady=5)

        tk.Label(
            self.preview_area,
            text="Перетаскивайте текст мышью, чтобы менять расположение",
            bg="#171A23",
            fg="#A5A8B3",
            font=("Arial", 10)
        ).pack(pady=12)

        self.update_preview()


    def add_section(self, text):

        tk.Label(
            self.panel,
            text=text,
            bg="#20232D",
            fg="#E7C77A",
            font=("Arial", 10, "bold"),
            anchor="w"
        ).pack(
            fill="x",
            padx=20,
            pady=(12, 5)
        )

    def add_field(self, label, variable):

        tk.Label(
            self.panel,
            text=label,
            bg="#20232D",
            fg="#D1D5DB",
            anchor="w",
            font=("Arial", 9)
        ).pack(
            fill="x",
            padx=20,
            pady=(4, 2)
        )

        entry = tk.Entry(
            self.panel,
            textvariable=variable,
            bg="#343947",
            fg="white",
            insertbackground="white",
            relief="flat",
            font=("Arial", 10)
        )

        entry.pack(
            fill="x",
            padx=20,
            ipady=6
        )

    def add_button(self, text, command):

        button = tk.Button(
            self.panel,
            text=text,
            command=command,
            bg="#343947",
            fg="white",
            activebackground="#50586B",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            font=("Arial", 9)
        )

        button.pack(
            fill="x",
            padx=20,
            pady=4,
            ipady=5
        )


    def bind_text_changes(self):

        variables = [
            self.title_var,
            self.description_var,
            self.date_var,
            self.time_var,
            self.place_var
        ]

        for variable in variables:

            variable.trace_add(
                "write",
                lambda *args: self.update_preview()
            )

    def update_preview(self):

        if not hasattr(self, "canvas"):
            return

        self.canvas.delete("all")

        if self.background_image is not None:

            image = ImageOps.fit(
                self.background_image.convert("RGB"),
                (self.poster_width, self.poster_height),
                method=Image.Resampling.LANCZOS
            )

            self.background_photo = ImageTk.PhotoImage(
                image
            )

            self.canvas.create_image(
                0,
                0,
                anchor="nw",
                image=self.background_photo
            )

        else:

            self.canvas.configure(bg=self.bg_color)

        elements = {
            "top": ("TOP SECRET", self.title_color, 17, True),
            "title": (self.title_var.get(), self.title_color,
                      self.font_size.get(), True),
            "description": (self.description_var.get(),
                            self.text_color, 17, False),
            "date": (self.date_var.get(), self.text_color, 16, True),
            "time": (self.time_var.get(), self.text_color, 16, False),
            "place": (self.place_var.get(), self.text_color, 15, False)
        }

        for name, data in elements.items():

            text, color, size, bold = data

            font_style = "bold" if bold else "normal"

            font = (
                self.font_family.get(),
                size,
                font_style
            )

            x, y = self.positions[name]

            item = self.canvas.create_text(
                x,
                y,
                text=text,
                fill=color,
                font=font,
                width=350,
                justify="center",
                tags=(name,)
            )

            self.canvas.tag_bind(
                item,
                "<ButtonPress-1>",
                lambda event, item_id=item:
                    self.start_drag(event, item_id)
            )

            self.canvas.tag_bind(
                item,
                "<B1-Motion>",
                lambda event, item_id=item:
                    self.drag_item(event, item_id)
            )


    def choose_background_color(self):

        color = colorchooser.askcolor(
            title="Выберите цвет фона",
            color=self.bg_color
        )

        if color[1]:

            self.bg_color = color[1]
            self.background_image = None

            self.update_preview()

    def choose_title_color(self):

        color = colorchooser.askcolor(
            title="Цвет заголовка",
            color=self.title_color
        )

        if color[1]:

            self.title_color = color[1]
            self.update_preview()

    def choose_text_color(self):

        color = colorchooser.askcolor(
            title="Цвет основного текста",
            color=self.text_color
        )

        if color[1]:

            self.text_color = color[1]
            self.update_preview()


    def choose_background_image(self):

        path = filedialog.askopenfilename(
            title="Выберите фотографию",
            filetypes=[
                ("Изображения", "*.png *.jpg *.jpeg *.webp *.bmp")
            ]
        )

        if path:

            try:

                self.background_image = Image.open(path)
                self.update_preview()

            except Exception as error:

                messagebox.showerror(
                    "Ошибка",
                    f"Не удалось открыть изображение:\n{error}"
                )


    def start_drag(self, event, item_id):

        self.drag_item_id = item_id

        self.last_x = event.x
        self.last_y = event.y

    def drag_item(self, event, item_id):

        dx = event.x - self.last_x
        dy = event.y - self.last_y

        self.canvas.move(item_id, dx, dy)

        self.last_x = event.x
        self.last_y = event.y

        coordinates = self.canvas.coords(item_id)

        for name in self.positions:

            if self.canvas.gettags(item_id)[0] == name:

                self.positions[name] = coordinates

                break

    def reset_positions(self):

        self.positions = {
            "top": [210, 65],
            "title": [210, 160],
            "description": [210, 250],
            "date": [210, 365],
            "time": [210, 410],
            "place": [210, 480]
        }

        self.update_preview()
