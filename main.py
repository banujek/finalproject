import customtkinter as ctk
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
            font=ctk.CTkFont(size=14),
        )
        self.string_srch.grid(row=0, column=0, padx=(0, 10), sticky="ew")

        self.search_button = ctk.CTkButton(
            search_frame,
            text="Найти",
            width=100,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold"),
        )
        self.search_button.grid(row=0, column=1, padx=(0, 8))

        self.res_frame = ctk.CTkFrame(self)
        self.res_frame.grid_columnconfigure(0, weight=1)
        self.res_frame.grid_rowconfigure(0, weight=1)

        self.text_cube = ctk.CTkTextbox(
            self.res_frame,
            font=ctk.CTkFont(family="Consolas", size=14)
        )
        self.text_cube.grid(row=0, column=0, padx=(10, 10), pady=(10, 0), sticky="nsew")
        self.res_visible = False


if __name__ == "__main__":
    app = Search_engine()
    app.mainloop()