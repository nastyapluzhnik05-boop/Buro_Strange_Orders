import re
import threading
from pathlib import Path
from poster.export import create_poster
from image_search.pixabay import search_images
from interface.image_picker import ImagePicker
import tkinter as tk
from tkinter import ttk, colorchooser, filedialog, messagebox
from PIL import Image, ImageTk
import tkinter.font as tkfont
from poster.font_selector import choose_font_family


class PosterEditor:

    def __init__(self, root, poster_data):
        self.root = root
        self.poster_data = poster_data

        self.window = tk.Toplevel(root)
        self.window.title("Бюро странных заказов — Редактор")
        self.window.geometry("1450x900")
        self.window.minsize(1150, 750)
        self.window.configure(bg="#171A23")

        self.poster_width = 460
        self.poster_height = 620

        self.bg_color = "#222B36"
        if poster_data.get("background_mode") == "none":
            self.bg_color = "#F4F0E8"
        self.background_image = None
        self.background_photo = None

        self.bg_zoom = 1.0
        self.bg_offset = None
        self.bg_base_size = None

        self.background_item_id = None
        self.bg_drag_start = None

        self.default_positions = {
            "top": [230, 65],
            "title": [230, 170],
            "description": [230, 280],
            "date": [230, 405],
            "time": [230, 450],
            "place": [230, 535],
        }

        self.positions = {
            key: value.copy()
            for key, value in self.default_positions.items()
        }

        self.variables = {
            "top": tk.StringVar(value="TOP SECRET"),
            "title": tk.StringVar(value=poster_data["title"]),
            "description": tk.StringVar(value=poster_data["description"]),
            "date": tk.StringVar(value=poster_data["date"]),
            "time": tk.StringVar(value=poster_data["time"]),
            "place": tk.StringVar(value=poster_data["place"]),
        }

        self.styles = {}
        for key in self.variables:
            self.styles[key] = {
                "font": "Arial",
                "size": 17 if key != "title" else 30,
                "bold": key in ("top", "title", "date"),
                "italic": False,
                "underline": False,
                "overstrike": False,
                "align": "center",
                "color": "#E7C77A" if key in ("top", "title") else "#FFFFFF",
            }
        
        self.apply_ai_colors(poster_data.get("colors", ""))
        # Автоматически выбираем шрифт заголовка по пожеланию пользователя
        available_fonts = tkfont.families(self.window)

        self.styles["title"]["font"] = choose_font_family(
            poster_data.get("font_mood", ""),
            available_fonts
        )
        # ВАЖНО: значение должно совпадать с одним из пунктов Combobox
        self.selected_element = tk.StringVar(value="Заголовок")

        self.drag_item_id = None
        self.drag_key = None 
        self.last_x = 0
        self.last_y = 0

        self.image_search_in_progress = False
        self.preview_render_job = None
        self.template_preview_photo = None

        self.create_interface()
        self.bind_text_changes()

        # Если ИИ подобрал описание фона, автоматически ищем изображения.
        if self.poster_data.get("image_description", "").strip():
            self.window.after(500, self.search_background_image)

    def apply_ai_colors(self, colors):
        """Применяет первый цвет к заголовку, второй — к остальному тексту."""

        color_patterns = {
            "белый": (r"бел(?:ый|ая|ое|ые|ого|ому|ым|ой|ых|ыми)", "#FFFFFF"),
            "синий": (r"син(?:ий|яя|ее|ие|его|ему|им|ей|их|ими)", "#2455A4"),
            "черный": (r"ч[её]рн(?:ый|ая|ое|ые|ого|ому|ым|ой|ых|ыми)", "#202020"),
            "золотой": (r"золот(?:ой|ая|ое|ые|ого|ому|ым|ом|ой)", "#E7C77A"),
            "красный": (r"красн(?:ый|ая|ое|ые|ого|ому|ым|ой|ых|ыми)", "#D62828"),
            "зеленый": (r"зелен(?:ый|ая|ое|ые|ого|ому|ым|ой)", "#228B22"),
            "розовый": (r"розов(?:ый|ая|ое|ые|ого|ому|ым|ой)", "#E75480"),
            "фиолетовый": (r"фиолетов(?:ый|ая|ое|ые|ого|ому|ым|ой)", "#800080"),
            "оранжевый": (r"оранжев(?:ый|ая|ое|ые|ого|ому|ым|ой)", "#F28C28"),
        }

        found_colors = []

        for name, (pattern, hex_color) in color_patterns.items():
            for match in re.finditer(pattern, colors.lower()):
                found_colors.append((match.start(), hex_color))

        found_colors.sort(key=lambda item: item[0])

        # Убираем повторения, сохраняя порядок
        unique_colors = []

        for _, color in found_colors:
            if color not in unique_colors:
                unique_colors.append(color)

        if len(unique_colors) >= 2:
            title_color = unique_colors[0]
            other_color = unique_colors[1]

            for key in self.styles:
                if key == "title":
                    self.styles[key]["color"] = title_color
                else:
                    self.styles[key]["color"] = other_color

    # ------------------------------------------------------------------
    #  Интерфейс
    # ------------------------------------------------------------------
    def create_interface(self):

        # ---------- Левая панель ----------
        self.panel_container = tk.Frame(
            self.window, bg="#20232D", width=400
        )
        self.panel_container.pack(side="left", fill="y")
        self.panel_container.pack_propagate(False)

        self.panel_canvas = tk.Canvas(
            self.panel_container,
            bg="#20232D",
            highlightthickness=0,
            width=380,
            yscrollincrement=30,
        )
        self.panel_canvas.pack(side="left", fill="both", expand=True)

        self.panel_scrollbar = tk.Scrollbar(
            self.panel_container,
            orient="vertical",
            command=self.panel_canvas.yview,
        )
        self.panel_scrollbar.pack(side="right", fill="y")

        self.panel_canvas.configure(
            yscrollcommand=self.panel_scrollbar.set
        )

        self.panel = tk.Frame(
            self.panel_canvas, bg="#20232D", width=380
        )
        self.panel_window = self.panel_canvas.create_window(
            (0, 0), window=self.panel, anchor="nw"
        )

        self.panel.bind("<Configure>", self.update_scroll_region)
        self.panel_canvas.bind("<Configure>", self.resize_panel)
        self.panel_canvas.bind_all("<MouseWheel>", self.mouse_wheel)  # Windows / macOS
        self.panel_canvas.bind_all("<Button-4>", self.mouse_wheel)    # Linux scroll up
        self.panel_canvas.bind_all("<Button-5>", self.mouse_wheel)    # Linux scroll down

        # ---------- Содержимое панели ----------
        tk.Label(
            self.panel,
            text="БЮРО СТРАННЫХ ЗАКАЗОВ",
            bg="#20232D",
            fg="#E7C77A",
            font=("Arial", 15, "bold"),
        ).pack(pady=(15, 4))

        tk.Label(
            self.panel,
            text="НАСТРОЙКИ АФИШИ",
            bg="#20232D",
            fg="#A5A8B3",
            font=("Arial", 9),
        ).pack(pady=(0, 10))

        self.add_section("ТЕКСТОВЫЕ ЭЛЕМЕНТЫ")

        names = {
            "title": "Заголовок",
            "description": "Описание",
            "date": "Дата",
            "time": "Время",
            "place": "Место",
        }

        for key, name in names.items():
            self.add_field(name, self.variables[key])

        self.add_section("ОФОРМЛЕНИЕ ВЫБРАННОГО ЭЛЕМЕНТА")

        self.element_box = ttk.Combobox(
            self.panel,
            textvariable=self.selected_element,
            values=["Верхняя надпись"] + list(names.values()),
            state="readonly",
        )
        self.element_keys = {
            value: key for key, value in names.items()
        }
        self.element_keys["Верхняя надпись"] = "top"

        self.element_box.pack(fill="x", padx=18, pady=4)
        self.element_box.bind(
            "<<ComboboxSelected>>", self.load_element_style
        )

        self.font_box = ttk.Combobox(
            self.panel,
            values=sorted(set(tkfont.families(self.window))),
            state="readonly",
        )
        self.font_box.pack(fill="x", padx=18, pady=4)
        self.font_box.bind(
            "<<ComboboxSelected>>",
            lambda event: self.change_style(
                "font", self.font_box.get()
            ),
        )

        self.size_var = tk.IntVar(value=30)
        self.size_box = tk.Spinbox(
            self.panel,
            from_=10,
            to=70,
            textvariable=self.size_var,
            command=self.change_size,
            bg="#343947",
            fg="white",
            buttonbackground="#454B5A",
        )
        self.size_box.pack(fill="x", padx=18, pady=4)
        self.size_var.trace_add(
            "write", lambda *args: self.change_size()
        )

        self.bold_var = tk.BooleanVar()
        self.italic_var = tk.BooleanVar()
        self.underline_var = tk.BooleanVar()
        self.overstrike_var = tk.BooleanVar()

        self.add_style_checkbox("Жирный", self.bold_var, "bold")
        self.add_style_checkbox("Курсив", self.italic_var, "italic")
        self.add_style_checkbox(
            "Подчёркивание", self.underline_var, "underline"
        )
        self.add_style_checkbox(
            "Зачёркивание", self.overstrike_var, "overstrike"
        )

        tk.Label(
            self.panel,
            text="ВЫРАВНИВАНИЕ",
            bg="#20232D",
            fg="#E7C77A",
            font=("Arial", 9, "bold"),
        ).pack(anchor="w", padx=18, pady=(10, 3))

        align_frame = tk.Frame(self.panel, bg="#20232D")
        align_frame.pack(fill="x", padx=18)

        for value, symbol in [
            ("left", "СЛЕВА"),
            ("center", "ЦЕНТР"),
            ("right", "СПРАВА"),
        ]:
            tk.Button(
                align_frame,
                text=symbol,
                command=lambda v=value: self.change_style("align", v),
                bg="#343947",
                fg="white",
                relief="flat",
                font=("Arial", 8),
            ).pack(side="left", expand=True, fill="x", padx=2)

        # Кнопка цвета — ВНЕ цикла!
        tk.Button(
            self.panel,
            text="Изменить цвет текста",
            command=self.choose_element_color,
            bg="#343947",
            fg="white",
            relief="flat",
        ).pack(fill="x", padx=18, pady=5, ipady=4)

        self.add_section("ФОНОВОЕ ИЗОБРАЖЕНИЕ")

        tk.Button(
            self.panel,
            text="Загрузить фотографию",
            command=self.choose_background_image,
            bg="#343947",
            fg="white",
            relief="flat",
        ).pack(fill="x", padx=18, pady=3, ipady=4)

        tk.Button(
            self.panel,
            text="НАЙТИ ИЗОБРАЖЕНИЕ ПО ОПИСАНИЮ",
            command=self.search_background_image,
            bg="#E7C77A",
            fg="#252936",
            relief="flat",
            cursor="hand2"
        ).pack(fill="x", padx=18, pady=5)

        zoom_frame = tk.Frame(self.panel, bg="#20232D")
        zoom_frame.pack(fill="x", padx=18, pady=4)

        tk.Button(
            zoom_frame,
            text="− Уменьшить",
            command=lambda: self.change_zoom(0.9),
            bg="#343947",
            fg="white",
            relief="flat",
        ).pack(side="left", expand=True, fill="x", padx=2)

        tk.Button(
            zoom_frame,
            text="+ Увеличить",
            command=lambda: self.change_zoom(1.1),
            bg="#343947",
            fg="white",
            relief="flat",
        ).pack(side="left", expand=True, fill="x", padx=2)

        tk.Button(
            self.panel,
            text="Цвет фона / подложки",
            command=self.choose_background_color,
            bg="#343947",
            fg="white",
            relief="flat",
        ).pack(fill="x", padx=18, pady=3, ipady=4)

        tk.Label(
            self.panel,
            text=(
                "Для перемещения фотографии зажмите "
                "правую кнопку мыши на афише."
            ),
            bg="#20232D",
            fg="#A5A8B3",
            font=("Arial", 8),
            wraplength=350,
        ).pack(padx=18, pady=5)

        self.add_section("ЗАВЕРШЕНИЕ")

        tk.Button(
            self.panel,
            text="↺  СБРОСИТЬ РАСПОЛОЖЕНИЕ",
            command=self.reset_positions,
            bg="#343947",
            fg="white",
            relief="flat",
            font=("Arial", 9, "bold"),
        ).pack(fill="x", padx=18, pady=5, ipady=5)

        self.ready_button = tk.Button(
            self.panel,
            text="✦  ОНА ИДЕАЛЬНА!  ✦",
            command=self.finish_poster,
            bg="#E7C77A",
            fg="#252936",
            activebackground="#F1D99C",
            relief="flat",
            cursor="hand2",
            font=("Arial", 11, "bold"),
        )
        self.ready_button.pack(
            fill="x", padx=18, pady=10, ipady=9
        )

        # ---------- Правая область предпросмотра ----------
        self.preview_area = tk.Frame(
            self.window, bg="#171A23"
        )
        self.preview_area.pack(
            side="right", fill="both", expand=True
        )

        tk.Label(
            self.preview_area,
            text="ПРЕДПРОСМОТР АФИШИ",
            bg="#171A23",
            fg="white",
            font=("Arial", 16, "bold"),
        ).pack(pady=15)

        self.canvas = tk.Canvas(
            self.preview_area,
            width=self.poster_width,
            height=self.poster_height,
            bg=self.bg_color,
            highlightthickness=1,
            highlightbackground="#454B5A",
        )
        self.canvas.pack(pady=5)

        tk.Label(
            self.preview_area,
            text=(
                "Левая кнопка — перемещение текста | "
                "Правая — перемещение фото"
            ),
            bg="#171A23",
            fg="#A5A8B3",
            font=("Arial", 9),
        ).pack(pady=10)

        # Глобальные биндинги для канваса
        self.canvas.bind(
            "<ButtonPress-3>", self.move_background_start
        )
        self.canvas.bind("<B3-Motion>", self.move_background)
        self.canvas.tag_bind(
            "all", "<ButtonPress-1>", self.start_drag
        )
        self.canvas.tag_bind("all", "<B1-Motion>", self.drag_item)

        # Первичная отрисовка
        self.update_preview()
        self.load_element_style()

    def search_background_image(self):
        """Ищет фон через Pixabay в отдельном потоке."""

        description = self.poster_data.get("image_description", "").strip()

        if not description:
            messagebox.showinfo(
                "Поиск изображения",
                "ИИ не указал описание фонового изображения."
            )
            return

        if self.image_search_in_progress:
            return

        self.image_search_in_progress = True

        def worker():
            try:
                results = search_images(description)
                error = None
            except Exception as e:
                results = []
                error = str(e)

            self.window.after(
                0,
                lambda: self.show_image_search_results(results, error)
            )

        threading.Thread(target=worker, daemon=True).start()


    def show_image_search_results(self, results, error):
        """Показывает результаты поиска в окне выбора."""

        self.image_search_in_progress = False

        if error:
            messagebox.showerror(
                "Ошибка поиска",
                f"Не удалось найти изображения:\n{error}"
            )
            return

        if not results:
            messagebox.showinfo(
                "Поиск изображения",
                "По вашему описанию ничего не найдено."
            )
            return

        ImagePicker(
            self.window,
            results,
            lambda image, item: self.set_background_image(image)
        )

    def set_background_image(self, image):
        """Устанавливает изображение, полученное из поиска."""

        self.background_image = image.convert("RGB")
        self.bg_zoom = 1.0
        self.bg_offset = None
        self.update_preview()

    # ------------------------------------------------------------------
    #  Скролл левой панели
    # ------------------------------------------------------------------
    def update_scroll_region(self, event=None):
        self.window.update_idletasks()          # ← форсируем расчёт геометрии
        bbox = self.panel_canvas.bbox("all")
        if bbox:
            self.panel_canvas.configure(scrollregion=bbox)

    def resize_panel(self, event):
        self.panel_canvas.itemconfigure(
            self.panel_window, width=event.width
        )

    def mouse_wheel(self, event):
    # Только если курсор над левой панелью
        mouse_x = self.window.winfo_pointerx()
        panel_left = self.panel_container.winfo_rootx()
        panel_right = panel_left + self.panel_container.winfo_width()
        if not (panel_left <= mouse_x <= panel_right):
            return

    # Linux
        num = getattr(event, "num", None)
        if num == 4:
            delta = -1
        elif num == 5:
            delta = 1
        else:
        # Windows (delta ±120) и macOS (delta ±1)
            d = getattr(event, "delta", 0)
            if abs(d) >= 120:
                delta = -int(d / 120)
            elif d != 0:
                delta = -1 if d > 0 else 1
            else:
                return

        self.panel_canvas.yview_scroll(delta, "units")

    def _all_children(self, widget):
        for child in widget.winfo_children():
            yield child
            yield from self._all_children(child)

    # ------------------------------------------------------------------
    #  Поля ввода
    # ------------------------------------------------------------------
    def add_field(self, label, variable):
        tk.Label(
            self.panel,
            text=label,
            bg="#20232D",
            fg="#D1D5DB",
            anchor="w",
            font=("Arial", 9),
        ).pack(fill="x", padx=18, pady=(3, 1))

        field = tk.Frame(self.panel, bg="#20232D", height=30)
        field.pack(fill="x", padx=18, pady=2)
        field.pack_propagate(False)

        canvas = tk.Canvas(
            field, bg="#20232D", highlightthickness=0, height=30
        )
        canvas.pack(fill="both", expand=True)

        canvas.bind(
            "<Configure>",
            lambda event, c=canvas: self.draw_field_background(
                c, event.width, event.height
            ),
        )

        entry = tk.Entry(
            canvas,
            textvariable=variable,
            bg="#F4F0E8",
            fg="#252936",
            insertbackground="#252936",
            relief="flat",
            bd=0,
            font=("Arial", 9),
        )

        canvas.create_window(
            10, 3, anchor="nw", width=320, height=23, window=entry
        )

    def draw_field_background(self, canvas, width, height):
        canvas.delete("background")
        self.rounded_rectangle(
            canvas, 0, 0, width, height, 12,
            fill="#F4F0E8", outline="", tags="background",
        )
        canvas.tag_lower("background")

    def rounded_rectangle(self, canvas, x1, y1, x2, y2, radius, **kwargs):
        points = [
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2, y2,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            x1, y1,
        ]
        return canvas.create_polygon(
            points, smooth=True, splinesteps=24, **kwargs
        )

    def add_section(self, text):
        tk.Label(
            self.panel,
            text=text,
            bg="#20232D",
            fg="#E7C77A",
            font=("Arial", 9, "bold"),
            anchor="w",
        ).pack(fill="x", padx=18, pady=(9, 4))

    def add_style_checkbox(self, text, variable, style_name):
        tk.Checkbutton(
            self.panel,
            text=text,
            variable=variable,
            command=lambda: self.change_style(
                style_name, variable.get()
            ),
            bg="#20232D",
            fg="white",
            activebackground="#20232D",
            activeforeground="#E7C77A",
            selectcolor="#343947",
            font=("Arial", 9),
        ).pack(anchor="w", padx=18)

    # ------------------------------------------------------------------
    #  Стили
    # ------------------------------------------------------------------
    def get_selected_key(self):
        return self.element_keys.get(
            self.selected_element.get(), "title"
        )

    def load_element_style(self, event=None):
        key = self.get_selected_key()
        style = self.styles[key]

        self.font_box.set(style["font"])
        self.size_var.set(style["size"])
        self.bold_var.set(style["bold"])
        self.italic_var.set(style["italic"])
        self.underline_var.set(style["underline"])
        self.overstrike_var.set(style["overstrike"])

        # update_preview здесь не нужен (trace на size_var уже вызовет),
        # но оставим для надёжности
        self.update_preview()

    def change_style(self, name, value):
        key = self.get_selected_key()
        self.styles[key][name] = value
        self.update_preview()

    def change_size(self):
        try:
            size = int(self.size_var.get())
            if 10 <= size <= 70:
                self.change_style("size", size)
        except (ValueError, tk.TclError):
            pass

    def choose_element_color(self):
        key = self.get_selected_key()
        color = colorchooser.askcolor(
            color=self.styles[key]["color"],
            title="Цвет выбранного элемента",
        )
        if color[1]:
            self.change_style("color", color[1])

    # ------------------------------------------------------------------
    #  Фон
    # ------------------------------------------------------------------
    def choose_background_color(self):
        color = colorchooser.askcolor(
            color=self.bg_color, title="Цвет фона"
        )
        if color[1]:
            self.bg_color = color[1]
            self.update_preview()

    def choose_background_image(self):
        path = filedialog.askopenfilename(
            title="Выберите фотографию",
            filetypes=[
                ("Изображения", "*.png *.jpg *.jpeg *.webp *.bmp")
            ],
        )
        if path:
            try:
                self.background_image = Image.open(path).convert("RGB")
                self.bg_zoom = 1.0
                self.bg_offset = None
                self.update_preview()
            except Exception as error:
                messagebox.showerror(
                    "Ошибка",
                    f"Не удалось открыть фотографию:\n{error}",
                )

    def change_zoom(self, factor):
        if self.background_image is None:
            messagebox.showinfo(
                "Фон", "Сначала загрузите фотографию."
            )
            return

        # страховка на случай, если offset ещё не инициализирован
        if self.bg_offset is None:
            width, height = self.get_background_size()
            self.bg_offset = [
                (self.poster_width - width) / 2,
                (self.poster_height - height) / 2,
            ]

        old_width, old_height = self.get_background_size()
        center_x = self.bg_offset[0] + old_width / 2
        center_y = self.bg_offset[1] + old_height / 2

        self.bg_zoom = max(0.2, min(5.0, self.bg_zoom * factor))

        new_width, new_height = self.get_background_size()
        self.bg_offset = [
            center_x - new_width / 2,
            center_y - new_height / 2,
        ]

        self.update_preview()

    def get_background_size(self):
        image_width, image_height = self.background_image.size
        base_scale = max(
            self.poster_width / image_width,
            self.poster_height / image_height,
        )
        width = int(image_width * base_scale * self.bg_zoom)
        height = int(image_height * base_scale * self.bg_zoom)
        return width, height

    def move_background_start(self, event):
        if self.background_image is None:
            return
        if self.bg_offset is None:
            width, height = self.get_background_size()
            self.bg_offset = [
                (self.poster_width - width) / 2,
                (self.poster_height - height) / 2,
            ]
        self.bg_drag_start = (event.x, event.y)

    def move_background(self, event):
        if (
            self.background_image is None
            or self.bg_drag_start is None
            or self.background_item_id is None
        ):
            return

        dx = event.x - self.bg_drag_start[0]
        dy = event.y - self.bg_drag_start[1]

        self.bg_offset[0] += dx
        self.bg_offset[1] += dy

        self.canvas.move(self.background_item_id, dx, dy)
        self.bg_drag_start = (event.x, event.y)

    # ------------------------------------------------------------------
    #  Отрисовка
    # ------------------------------------------------------------------
    def bind_text_changes(self):
        for variable in self.variables.values():
            variable.trace_add(
                "write", lambda *args: self.update_preview()
            )

    def update_preview(self):
        if not hasattr(self, "canvas"):
            return

        if self.preview_render_job is not None:
            self.window.after_cancel(self.preview_render_job)

        self.preview_render_job = self.window.after(
            250,
            self.render_template_preview
        )

    def render_template_preview(self):
        self.preview_render_job = None

        try:
            # Собираем актуальные данные из полей редактора.
            for key, variable in self.variables.items():
                if key != "top":
                    self.poster_data[key] = variable.get()

            # Получаем выбранный шаблон.
            template_id = self.poster_data.get("template", "secret")

            if template_id not in ("secret", "retro", "horror"):
                template_id = "secret"

            self.poster_data["template"] = template_id

            # Создаём временную афишу.
            preview_dir = (
                Path(__file__).resolve().parents[1]
                / "projects"
                / "template_previews"
            )

            preview_dir.mkdir(parents=True, exist_ok=True)

            preview_path = preview_dir / "editor_preview.png"

            create_poster(
                self.poster_data,
                str(preview_path)
            )

            # Загружаем результат.
            image = Image.open(preview_path).convert("RGB")

            # Масштабируем под размер холста, сохраняя пропорции.
            image.thumbnail(
                (self.poster_width, self.poster_height),
                Image.Resampling.LANCZOS
            )

            self.template_preview_photo = ImageTk.PhotoImage(image)

            self.canvas.delete("all")
            self.canvas.configure(bg=self.bg_color)

            x = (self.poster_width - image.width) // 2
            y = (self.poster_height - image.height) // 2

            self.canvas.create_image(
                x,
                y,
                anchor="nw",
                image=self.template_preview_photo
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка шаблона",
                f"Не удалось отобразить выбранный шаблон:\n{error}"
            )

        for key, variable in self.variables.items():
            style = self.styles[key]

            font = tkfont.Font(
                root=self.window,
                family=style["font"],
                size=style["size"],
                weight="bold" if style["bold"] else "normal",
                slant="italic" if style["italic"] else "roman",
                underline=style["underline"],
                overstrike=style["overstrike"],
            )

            x, y = self.positions[key]

            anchor = {
                "left": "w",
                "center": "center",
                "right": "e",
            }[style["align"]]

            self.canvas.create_text(
                x,
                y,
                text=variable.get(),
                fill=style["color"],
                font=font,
                anchor=anchor,
                width=380,
                justify=style["align"],
                tags=(key,),
            )

    # ------------------------------------------------------------------
    #  Перетаскивание текста
    # ------------------------------------------------------------------
    def start_drag(self, event):
        item = self.canvas.find_closest(event.x, event.y)
        if not item:
            return
        item = item[0]
        tags = self.canvas.gettags(item)

    # 1. Сначала проверяем текстовые элементы (у них приоритет)
        for key in self.variables:
            if key in tags:
                self.drag_item_id = item
                self.drag_key = key
                self.last_x = event.x
                self.last_y = event.y
                return

    # 2. Если текст не попал — проверяем фоновое фото
        if item == self.background_item_id:
            self.drag_item_id = item
            self.drag_key = "__background__"
            self.last_x = event.x
            self.last_y = event.y
            return

        self.drag_item_id = None
        self.drag_key = None

    def drag_item(self, event):
        if self.drag_item_id is None:
            return

        dx = event.x - self.last_x
        dy = event.y - self.last_y

        self.canvas.move(self.drag_item_id, dx, dy)

        if self.drag_key == "__background__":
        # Сохраняем позицию фона, чтобы она не сбрасывалась при перерисовке
            if self.bg_offset is not None:
                self.bg_offset[0] += dx
                self.bg_offset[1] += dy
        elif self.drag_key in self.positions:
            self.positions[self.drag_key] = list(
                self.canvas.coords(self.drag_item_id)
            )

        self.last_x = event.x
        self.last_y = event.y

    def reset_positions(self):
    # 1. Позиции текста
        self.positions = {
            key: value.copy()
            for key, value in self.default_positions.items()
        }

    # 2. Стили — возвращаем к дефолтным (как в __init__)
        for key in self.variables:
            self.styles[key] = {
                "font": "Arial",
                "size": 17 if key != "title" else 30,
                "bold": key in ("top", "title", "date"),
                "italic": False,
                "underline": False,
                "overstrike": False,
                "align": "center",
                "color": "#E7C77A" if key in ("top", "title") else "#FFFFFF",
            }

    # 3. Фон — убираем картинку и возвращаем цвет по умолчанию
        self.background_image = None
        self.background_photo = None
        self.background_item_id = None
        self.bg_color = "#222B36"
        self.bg_zoom = 1.0
        self.bg_offset = None
        self.bg_base_size = None
        self.bg_drag_start = None

    # 4. Текстовое содержимое НЕ трогаем — переменные остаются как есть

    # 5. Обновляем панель (чтобы спинбокс/чекбоксы/шрифт показали дефолт)
        self.load_element_style()

        self.window.update_idletasks()
        self.update_scroll_region()

    # 6. Перерисовываем афишу
        self.update_preview()

        messagebox.showinfo(
            "Расположение",
            "Афиша сброшена к настройкам по умолчанию.\n"
            "Текст сохранён.",
        )

    def finish_poster(self):
    # Переносим актуальный текст из полей редактора в данные афиши
        for key, variable in self.variables.items():
            if key != "top":
                self.poster_data[key] = variable.get()

    # Предлагаем имя файла
        filename = filedialog.asksaveasfilename(
            parent=self.window,
            title="Сохранить афишу",
            defaultextension=".png",
            initialfile="my_poster.png",
            filetypes=[
                ("PNG изображение", "*.png")
            ]
        )

    # Если пользователь нажал «Отмена»
        if not filename:
            return

        try:
            saved_path = create_poster(self.poster_data, filename)

            messagebox.showinfo(
                "Афиша сохранена",
                f"Афиша успешно сохранена!\n\n{saved_path}",
                parent=self.window
            )

        except Exception as error:
            messagebox.showerror(
                "Ошибка сохранения",
                f"Не удалось сохранить афишу:\n\n{error}",
                parent=self.window
            )