import customtkinter as ctk
import lectures as lec
from PIL import Image, ImageTk

class Search_engine(ctk.CTk):

    def __init__(self) -> None:
        super().__init__()

        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("green")

        self.title("Поисковик")
        self.geometry("800x500")
        self.iconbitmap("logo.ico")

        self.interfes()

    def interfes(self) -> None:
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        search_frame = ctk.CTkFrame(self, fg_color="transparent")
        search_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        search_frame.grid_columnconfigure(0, weight=1)

        self.string_srch = ctk.CTkEntry(
            search_frame,
            placeholder_text="Введите запрос и нажмите Enter...",
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.string_srch.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        self.string_srch.bind("<Return>", self.search)

        self.search_button = ctk.CTkButton(
            search_frame,
            text="Найти",
            width=100,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.search
        )
        self.search_button.grid(row=0, column=1, padx=(0, 8))

        self.search_button = ctk.CTkButton(
            search_frame,
            text="Найти",
            width=100,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.search
        )
        self.search_button.grid(row=0, column=1, padx=(0, 8))

        self.clear_button = ctk.CTkButton(
            search_frame,
            text="Скрыть",
            width=90,
            height=40,
            fg_color="gray40",
            hover_color="gray30",
            font=ctk.CTkFont(size=13),
            command=self.clear_res
        )
        #
        self.clear_button.grid(row=0, column=2)

        self.status = ctk.CTkLabel(
            self,
            text="Введите запрос выше",
            anchor="w",
            text_color="gray",
            font=ctk.CTkFont(size=13)
        )
        self.status.grid(row=1, column=0, padx=24, pady=(0, 8), sticky="ew")

        self.res_frame = ctk.CTkFrame(self)
        self.res_frame.grid_columnconfigure(0, weight=1)
        self.res_frame.grid_rowconfigure(0, weight=1)

        self.text_cube = ctk.CTkTextbox(
            self.res_frame,
            font=ctk.CTkFont(family="Consolas", size=14)
        )
        self.text_cube.grid(row=0, column=0, padx=(10, 10), pady=(10, 0), sticky="nsew")
        self.res_visible = False

    def search(self, event=None) -> None:
        query = self.string_srch.get().strip()
        if not query:
            self.clear_res()
            self.status.configure(text="Не оставляйте строку пустой, ей одиноко")
            return

        query = query.lower()
        item = []
        for key, values in lec.database.items():
            if query in key.lower():
                item.append(values)

        if item:
            final_text = "".join(item)
            self.status.configure(
                text=f"Найдено совпадений по запросу «{query}»: {len(item)}"
            )
        else:
            final_text = (
                f"Результат поиска по запросу: «{query}»\n"
                "\n"
                f"В локальной базе точных совпадений для «{query}» не найдено\n"
                f"Попробуйте запросы: {', '.join(lec.database.keys())}."
            )
            self.status.configure(
                text=f"Оикрыт запрос «{query}»"
            )
        self.show_text(final_text)

    def show_text(self, text: str) -> None:
        if not self.res_visible:
            self.res_frame.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="nsew")
            self.res_visible = True

        self.text_cube.configure(state="normal")
        self.text_cube.delete("1.0", "end")
        self.text_cube.insert("1.0", text)
        self.text_cube.configure(state="disabled")

    def clear_res(self) -> None:
        self.string_srch.delete(0, "end")
        if self.res_visible:
            self.res_frame.grid_forget()
            self.res_visible = False
        self.status.configure(text="Введите запрос выше")


if __name__ == "__main__":
    app = Search_engine()
    app.mainloop()