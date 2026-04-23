import customtkinter as ctk
from frames import HomeFrame, TransfersFrame, HistoryFrame

class BankApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Настройка главного окна
        self.title("FakeBank")
        self.geometry("400x700")
        self.resizable(False, False)
        
        # Настройка темы
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        
        # Контейнер для фреймов
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Текущий фрейм
        self.current_frame = None
        
        # Навигационные кнопки
        self.create_navigation()
        
        # Показываем главный экран
        self.show_frame(HomeFrame)
    
    def create_navigation(self):
        """Создает навигационные кнопки внизу"""
        nav_frame = ctk.CTkFrame(self.container, height=60, fg_color="#1a1a1a")
        nav_frame.pack(side="bottom", fill="x", pady=(10, 0))
        nav_frame.pack_propagate(False)
        
        # Кнопка "Главная"
        home_btn = ctk.CTkButton(
            nav_frame, 
            text="🏠 Главная", 
            command=lambda: self.show_frame(HomeFrame),
            corner_radius=15,
            height=40,
            fg_color="#2d2d2d",
            hover_color="#3d3d3d"
        )
        home_btn.pack(side="left", expand=True, padx=5, pady=10)
        
        # Кнопка "Переводы"
        transfer_btn = ctk.CTkButton(
            nav_frame, 
            text="💸 Переводы", 
            command=lambda: self.show_frame(TransfersFrame),
            corner_radius=15,
            height=40,
            fg_color="#2d2d2d",
            hover_color="#3d3d3d"
        )
        transfer_btn.pack(side="left", expand=True, padx=5, pady=10)
        
        # Кнопка "История"
        history_btn = ctk.CTkButton(
            nav_frame, 
            text="📜 История", 
            command=lambda: self.show_frame(HistoryFrame),
            corner_radius=15,
            height=40,
            fg_color="#2d2d2d",
            hover_color="#3d3d3d"
        )
        history_btn.pack(side="left", expand=True, padx=5, pady=10)
    
    def show_frame(self, frame_class):
        """Показывает указанный фрейм"""
        if self.current_frame:
            self.current_frame.destroy()
        
        self.current_frame = frame_class(self.container, self)
        self.current_frame.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = BankApp()
    app.mainloop()
