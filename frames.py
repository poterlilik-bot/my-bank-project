import customtkinter as ctk

class HomeFrame(ctk.CTkFrame):
    """Главная страница с балансом"""
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller
        
        # Заголовок
        title = ctk.CTkLabel(
            self, 
            text="💳 Моя Карта", 
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#ffffff"
        )
        title.pack(pady=(20, 10))
        
        # Карточка с балансом
        balance_card = ctk.CTkFrame(self, corner_radius=20, fg_color="#2d2d2d")
        balance_card.pack(fill="x", padx=10, pady=20)
        
        balance_label = ctk.CTkLabel(
            balance_card, 
            text="Баланс", 
            font=ctk.CTkFont(size=16),
            text_color="#aaaaaa"
        )
        balance_label.pack(pady=(20, 5))
        
        balance_amount = ctk.CTkLabel(
            balance_card, 
            text="₽ 125,450.00", 
            font=ctk.CTkFont(size=32, weight="bold"),
            text_color="#ffffff"
        )
        balance_amount.pack(pady=(0, 20))
        
        # Быстрые действия
        actions_frame = ctk.CTkFrame(self, fg_color="transparent")
        actions_frame.pack(fill="x", padx=10, pady=10)
        
        pay_btn = ctk.CTkButton(
            actions_frame, 
            text="💡 Оплата", 
            corner_radius=15,
            height=50,
            fg_color="#3d3d3d",
            hover_color="#4d4d4d"
        )
        pay_btn.pack(side="left", expand=True, padx=5)
        
        topup_btn = ctk.CTkButton(
            actions_frame, 
            text="📥 Пополнить", 
            corner_radius=15,
            height=50,
            fg_color="#3d3d3d",
            hover_color="#4d4d4d"
        )
        topup_btn.pack(side="left", expand=True, padx=5)


class TransfersFrame(ctk.CTkFrame):
    """Страница переводов"""
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller
        
        # Заголовок
        title = ctk.CTkLabel(
            self, 
            text="💸 Переводы", 
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#ffffff"
        )
        title.pack(pady=(20, 20))
        
        # Поле ввода номера карты
        card_label = ctk.CTkLabel(
            self, 
            text="Номер карты получателя", 
            font=ctk.CTkFont(size=14),
            text_color="#aaaaaa"
        )
        card_label.pack(anchor="w", padx=10)
        
        card_entry = ctk.CTkEntry(
            self, 
            placeholder_text="0000 0000 0000 0000",
            height=50,
            corner_radius=15,
            border_width=2,
            border_color="#3d3d3d",
            fg_color="#2d2d2d"
        )
        card_entry.pack(fill="x", padx=10, pady=10)
        
        # Поле ввода суммы
        amount_label = ctk.CTkLabel(
            self, 
            text="Сумма перевода (₽)", 
            font=ctk.CTkFont(size=14),
            text_color="#aaaaaa"
        )
        amount_label.pack(anchor="w", padx=10)
        
        amount_entry = ctk.CTkEntry(
            self, 
            placeholder_text="0.00",
            height=50,
            corner_radius=15,
            border_width=2,
            border_color="#3d3d3d",
            fg_color="#2d2d2d"
        )
        amount_entry.pack(fill="x", padx=10, pady=10)
        
        # Кнопка перевода
        transfer_btn = ctk.CTkButton(
            self, 
            text="Перевести", 
            height=50,
            corner_radius=15,
            fg_color="#007AFF",
            hover_color="#0056b3",
            font=ctk.CTkFont(size=16, weight="bold")
        )
        transfer_btn.pack(fill="x", padx=10, pady=30)


class HistoryFrame(ctk.CTkFrame):
    """Страница истории транзакций"""
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="transparent")
        self.controller = controller
        
        # Заголовок
        title = ctk.CTkLabel(
            self, 
            text="📜 История операций", 
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#ffffff"
        )
        title.pack(pady=(20, 20))
        
        # Примеры транзакций
        transactions = [
            {"name": "Магазин продуктов", "amount": "-2,350.00", "date": "Сегодня"},
            {"name": "Зарплата", "amount": "+85,000.00", "date": "Вчера"},
            {"name": "Кафе", "amount": "-890.00", "date": "23 окт"},
            {"name": "Такси", "amount": "-450.00", "date": "22 окт"},
            {"name": "Интернет", "amount": "-550.00", "date": "20 окт"}
        ]
        
        # Скролл для транзакций
        scrollable_frame = ctk.CTkScrollableFrame(self, fg_color="#2d2d2d", corner_radius=15)
        scrollable_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        for trans in transactions:
            trans_frame = ctk.CTkFrame(scrollable_frame, fg_color="transparent")
            trans_frame.pack(fill="x", pady=5, padx=10)
            
            # Название и дата
            name_date_frame = ctk.CTkFrame(trans_frame, fg_color="transparent")
            name_date_frame.pack(side="left", fill="both", expand=True)
            
            name_label = ctk.CTkLabel(
                name_date_frame, 
                text=trans["name"], 
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color="#ffffff",
                anchor="w"
            )
            name_label.pack(anchor="w")
            
            date_label = ctk.CTkLabel(
                name_date_frame, 
                text=trans["date"], 
                font=ctk.CTkFont(size=12),
                text_color="#888888",
                anchor="w"
            )
            date_label.pack(anchor="w")
            
            # Сумма
            color = "#4CAF50" if trans["amount"].startswith("+") else "#ffffff"
            amount_label = ctk.CTkLabel(
                trans_frame, 
                text=trans["amount"], 
                font=ctk.CTkFont(size=16, weight="bold"),
                text_color=color,
                anchor="e"
            )
            amount_label.pack(side="right", padx=10)
            
            # Разделитель
            separator = ctk.CTkFrame(scrollable_frame, height=1, fg_color="#3d3d3d")
            separator.pack(fill="x", pady=10, padx=10)
