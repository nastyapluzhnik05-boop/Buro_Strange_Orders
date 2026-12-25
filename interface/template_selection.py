
import tkinter as tk
from pathlib import Path
from PIL import Image, ImageTk
from poster.export import create_poster


class TemplateSelectionWindow:
    """Окно выбора оформления афиши."""

    BG = "#171A23"
    PANEL = "#20232D"
    CARD = "#292D39"
    CARD_SELECTED = "#343947"
    GOLD = "#E7C77A"
    GOLD_HOVER = "#F1D99C"
    TEXT = "#F4F0E8"
    MUTED = "#A5A8B3"
    DARK_TEXT = "#252936"

    OPTIONS = {
        "secret": {
            "title": "СЕКРЕТНОЕ ДОСЬЕ",
            "subtitle": "Таинственная атмосфера",
            "symbol": "✦",
            "color": "#343947",
            "mode": "template",
        },
        "retro": {
            "title": "РЕТРО",
            "subtitle": "Винтаж и ностальгия",
            "symbol": "❖",
            "color": "#72513D",
            "mode": "template",
        },
        "horror": {
            "title": "ХОРРОР",
            "subtitle": "Мрачная и загадочная",
            "symbol": "☠",
            "color": "#512B32",
            "mode": "template",
        },
        "ai_image": {
            "title": "ФОТО ОТ ИИ",
            "subtitle": "Изображение по описанию",
            "symbol": "✧",
            "color": "#344B55",
            "mode": "ai_image",
        },
        "none": {
            "title": "БЕЗ ФОНА",
            "subtitle": "Чистый холст для дизайна",
            "symbol": "□",
            "color": "#454B5A",
            "mode": "none",
        },
    }

    def __init__(self, root, poster_data, on_continue=None):
        self.root = root
        self.poster_data = poster_data.copy()
        self.on_continue = on_continue

        self.selected_option = None
        self.option_cards = {}

        self.window = tk.Toplevel(root)
        self.window.title("Бюро странных заказов — Выбор оформления")
        self.window.geometry("900x700")
        self.window.minsize(760, 620)
        self.window.configure(bg=self.BG)

        self.window.transient(root)
        self.window.grab_set()

        self.create_interface()

    def create_interface(self):
        self.preview_images = {}
        main = tk.Frame(self.window, bg=self.BG)
        main.pack(fill="both", expand=True, padx=35, pady=25)

        tk.Label(
            main,
            text="✦   BUREAU OF STRANGE ORDERS   ✦",
            font=("Arial", 10, "bold"),
            fg=self.GOLD,
            bg=self.BG,
        ).pack(pady=(5, 12))

        tk.Label(
            main,
            text="ВЫБЕРИТЕ ОФОРМЛЕНИЕ АФИШИ",
            font=("Arial", 21, "bold"),
            fg=self.TEXT,
            bg=self.BG,
        ).pack(pady=(0, 8))

        tk.Label(
            main,
            text=(
                "Выберите один из готовых стилей "
                "или создайте собственный вариант."
            ),
            font=("Arial", 10),
            fg=self.MUTED,
            bg=self.BG,
        ).pack(pady=(0, 22))

        cards_frame = tk.Frame(main, bg=self.BG)
        cards_frame.pack(fill="both", expand=True)

        # Три готовых шаблона
        self.create_option_card(
            cards_frame, "secret", 0, 0
        )
        self.create_option_card(
            cards_frame, "retro", 0, 1
        )
        self.create_option_card(
            cards_frame, "horror", 0, 2
        )

        # Два дополнительных варианта
        self.create_option_card(
            cards_frame, "ai_image", 1, 0
        )
        self.create_option_card(
            cards_frame, "none", 1, 1
        )

        tk.Label(
            main,
            text=(
                "Вариант «Фото от ИИ» выберет режим фонового изображения. "
                "Саму генерацию подключим отдельно."
            ),
            font=("Arial", 8),
            fg=self.MUTED,
            bg=self.BG,
            wraplength=700,
        ).pack(pady=(12, 8))

        self.continue_button = tk.Button(
            main,
            text="✦  ФИНАЛЬНЫЕ ШТРИХИ  ✦",
            command=self.continue_to_editor,
            state="disabled",
            font=("Arial", 11, "bold"),
            bg="#555967",
            fg="#B9BBC5",
            activebackground=self.GOLD_HOVER,
            activeforeground=self.DARK_TEXT,
            disabledforeground="#B9BBC5",
            relief="flat",
            cursor="arrow",
            padx=25,
            pady=12,
        )
        self.continue_button.pack(pady=(8, 5), ipadx=20)

        tk.Label(
            main,
            text="ВАША ИДЕЯ — НАША РАБОТА",
            font=("Arial", 8, "bold"),
            fg="#777C8B",
            bg=self.BG,
        ).pack(pady=(8, 0))

    def create_option_card(self, parent, option_id, row, column):
        option = self.OPTIONS[option_id]

        card = tk.Frame(
            parent,
            bg=self.CARD,
            highlightthickness=2,
            highlightbackground="#454B5A",
            cursor="hand2",
        )
        card.grid(
            row=row,
            column=column,
            padx=9,
            pady=9,
            sticky="nsew",
        )

        parent.grid_columnconfigure(column, weight=1)
        parent.grid_rowconfigure(row, weight=1)

        preview = tk.Frame(
            card,
            bg=option["color"],
            height=155,
        )
        preview.pack(fill="x", padx=10, pady=(10, 5))
        preview.pack_propagate(False)

        if option_id in ("secret", "retro", "horror"):

            try:
        # Создаём настоящую афишу для предварительного просмотра
                preview_data = self.poster_data.copy()
                preview_data["template"] = option_id

                preview_dir = Path("projects/template_previews")
                preview_dir.mkdir(parents=True, exist_ok=True)

                preview_path = preview_dir / f"{option_id}_preview.png"

                create_poster(
                    preview_data,
                    str(preview_path)
                )

                image = Image.open(preview_path).convert("RGB")
                image.thumbnail((150, 145), Image.Resampling.LANCZOS)

                photo = ImageTk.PhotoImage(image)

                self.preview_images[option_id] = photo

                image_label = tk.Label(
                    preview,
                    image=photo,
                    bg=option["color"]
                )
                image_label.pack(expand=True)

            except Exception as error:
                tk.Label(
                    preview,
                    text=option["symbol"],
                    font=("Arial", 38, "bold"),
                    fg=self.GOLD,
                    bg=option["color"]
                ).pack(expand=True)

                print(f"Ошибка создания превью {option_id}: {error}")

        else:
            tk.Label(
                preview,
                text=option["symbol"],
                font=("Arial", 38, "bold"),
                fg=self.GOLD,
                bg=option["color"]
            ).pack(expand=True)

        title = tk.Label(
            card,
            text=option["title"],
            font=("Arial", 10, "bold"),
            fg=self.TEXT,
            bg=self.CARD,
        )
        title.pack(pady=(7, 3))

        subtitle = tk.Label(
            card,
            text=option["subtitle"],
            font=("Arial", 8),
            fg=self.MUTED,
            bg=self.CARD,
        )
        subtitle.pack(pady=(0, 10))

        self.option_cards[option_id] = {
            "card": card,
            "preview": preview,
            "title": title,
            "subtitle": subtitle,
        }

        # Нажатие на любую часть карточки выбирает вариант.
        for widget in (card, preview, title, subtitle):
            widget.bind(
                "<Button-1>",
                lambda event, key=option_id: self.select_option(key),
            )

    def select_option(self, option_id):
        self.selected_option = option_id

        for key, widgets in self.option_cards.items():
            selected = key == option_id

            widgets["card"].configure(
                bg=self.CARD_SELECTED if selected else self.CARD,
                highlightbackground=self.GOLD if selected else "#454B5A",
            )

            widgets["title"].configure(
                bg=self.CARD_SELECTED if selected else self.CARD,
                fg=self.GOLD if selected else self.TEXT,
            )

            widgets["subtitle"].configure(
                bg=self.CARD_SELECTED if selected else self.CARD
            )

        self.continue_button.configure(
            state="normal",
            bg=self.GOLD,
            fg=self.DARK_TEXT,
            cursor="hand2",
        )

    def continue_to_editor(self):
        if not self.selected_option:
            return

        selected = self.OPTIONS[self.selected_option]

        # Для трёх готовых вариантов используем реальные ID шаблонов.
        if selected["mode"] == "template":
            self.poster_data["template"] = self.selected_option
            self.poster_data["background_mode"] = "template"

        elif self.selected_option == "ai_image":
            # Не подменяем ID шаблона несуществующим значением.
            self.poster_data["background_mode"] = "ai_image"

        elif self.selected_option == "none":
            self.poster_data["background_mode"] = "none"

        if self.on_continue:
            self.on_continue(self.poster_data)

        self.window.destroy()
