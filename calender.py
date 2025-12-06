import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
from datetime import datetime, timedelta
from PIL import Image, ImageTk
import calendar

class ImageCalendarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("圖片日曆備忘錄")
        self.root.geometry("1400x800")
        self.root.configure(bg="#1a1a2e")
        
        # 資料檔案
        self.memo_file = "memos.json"
        self.image_file = "images.json"
        self.memos = self.load_data(self.memo_file)
        self.images = self.load_data(self.image_file)
        
        # 當前日期
        self.current_date = datetime.now()
        self.selected_date = None
        
        # 圖片快取
        self.image_cache = {}
        
        # 建立UI
        self.create_widgets()
        self.update_calendar()
        
    def load_data(self, filename):
        """載入資料"""
        if os.path.exists(filename):
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_data(self, data, filename):
        """儲存資料"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def create_widgets(self):
        """建立UI元件"""
        # 頂部標題列
        header = tk.Frame(self.root, bg="#16213e", height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title = tk.Label(header, text="📸 圖片日曆", 
                        font=("微軟正黑體", 24, "bold"),
                        bg="#16213e", fg="#ffffff")
        title.pack(side=tk.LEFT, padx=30, pady=20)
        
        # 月份導航
        nav_frame = tk.Frame(header, bg="#16213e")
        nav_frame.pack(side=tk.RIGHT, padx=30)
        
        prev_btn = tk.Button(nav_frame, text="◀", 
                            command=self.prev_month,
                            font=("Arial", 16, "bold"),
                            bg="#0f3460", fg="white",
                            relief=tk.FLAT, padx=15, pady=5,
                            cursor="hand2")
        prev_btn.pack(side=tk.LEFT, padx=5)
        
        self.month_label = tk.Label(nav_frame, text="", 
                                   font=("微軟正黑體", 16, "bold"),
                                   bg="#16213e", fg="#e94560",
                                   width=15)
        self.month_label.pack(side=tk.LEFT, padx=10)
        
        next_btn = tk.Button(nav_frame, text="▶", 
                            command=self.next_month,
                            font=("Arial", 16, "bold"),
                            bg="#0f3460", fg="white",
                            relief=tk.FLAT, padx=15, pady=5,
                            cursor="hand2")
        next_btn.pack(side=tk.LEFT, padx=5)
        
        today_btn = tk.Button(nav_frame, text="今天", 
                             command=self.goto_today,
                             font=("微軟正黑體", 11),
                             bg="#e94560", fg="white",
                             relief=tk.FLAT, padx=15, pady=5,
                             cursor="hand2")
        today_btn.pack(side=tk.LEFT, padx=10)
        
        # 主要內容區
        main_frame = tk.Frame(self.root, bg="#1a1a2e")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # 左側：日曆網格
        left_frame = tk.Frame(main_frame, bg="#1a1a2e")
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # 星期標題
        weekdays = ["週一", "週二", "週三", "週四", "週五", "週六", "週日"]
        week_frame = tk.Frame(left_frame, bg="#1a1a2e")
        week_frame.pack(fill=tk.X, pady=(0, 10))
        
        for day in weekdays:
            label = tk.Label(week_frame, text=day,
                           font=("微軟正黑體", 11, "bold"),
                           bg="#16213e", fg="#ffffff",
                           width=12, height=1)
            label.pack(side=tk.LEFT, padx=2, expand=True, fill=tk.X)
        
        # 日曆網格容器
        self.calendar_frame = tk.Frame(left_frame, bg="#1a1a2e")
        self.calendar_frame.pack(fill=tk.BOTH, expand=True)
        
        # 右側：備忘錄面板
        right_frame = tk.Frame(main_frame, bg="#16213e", width=400)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(10, 0))
        right_frame.pack_propagate(False)
        
        # 備忘錄標題
        memo_header = tk.Frame(right_frame, bg="#16213e")
        memo_header.pack(fill=tk.X, padx=20, pady=20)
        
        memo_title = tk.Label(memo_header, text="📝 備忘錄", 
                             font=("微軟正黑體", 16, "bold"),
                             bg="#16213e", fg="#ffffff")
        memo_title.pack(anchor=tk.W)
        
        self.date_display = tk.Label(memo_header, text="請選擇日期", 
                                    font=("微軟正黑體", 11),
                                    bg="#16213e", fg="#a8a8a8")
        self.date_display.pack(anchor=tk.W, pady=(5, 0))
        
        # 備忘錄文字框
        text_container = tk.Frame(right_frame, bg="#0f3460")
        text_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 10))
        
        scrollbar = tk.Scrollbar(text_container)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.memo_text = tk.Text(text_container,
                                font=("微軟正黑體", 10),
                                wrap=tk.WORD,
                                yscrollcommand=scrollbar.set,
                                bg="#0f3460", fg="#ffffff",
                                insertbackground="white",
                                relief=tk.FLAT,
                                padx=15, pady=15)
        self.memo_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.memo_text.yview)
        
        # 按鈕區
        btn_container = tk.Frame(right_frame, bg="#16213e")
        btn_container.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        save_btn = tk.Button(btn_container, text="💾 儲存",
                            command=self.save_memo,
                            font=("微軟正黑體", 11, "bold"),
                            bg="#00d9ff", fg="#1a1a2e",
                            relief=tk.FLAT, padx=20, pady=10,
                            cursor="hand2")
        save_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        
        delete_btn = tk.Button(btn_container, text="🗑️ 刪除",
                              command=self.delete_memo,
                              font=("微軟正黑體", 11, "bold"),
                              bg="#e94560", fg="white",
                              relief=tk.FLAT, padx=20, pady=10,
                              cursor="hand2")
        delete_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(5, 0))
    
    def update_calendar(self):
        """更新日曆顯示"""
        # 清空現有日曆
        for widget in self.calendar_frame.winfo_children():
            widget.destroy()
        
        # 更新月份標籤
        month_text = f"{self.current_date.year}年 {self.current_date.month}月"
        self.month_label.config(text=month_text)
        
        # 獲取當月資訊
        year = self.current_date.year
        month = self.current_date.month
        
        # 獲取當月第一天是星期幾（0=週一，6=週日）
        first_day = datetime(year, month, 1)
        first_weekday = first_day.weekday()
        
        # 獲取當月天數
        month_days = calendar.monthrange(year, month)[1]
        
        # 建立日曆格子
        row = 0
        col = first_weekday
        
        for day in range(1, month_days + 1):
            date_str = f"{year}-{month:02d}-{day:02d}"
            self.create_day_cell(row, col, day, date_str)
            
            col += 1
            if col > 6:
                col = 0
                row += 1
    
    def create_day_cell(self, row, col, day, date_str):
        """建立日期格子"""
        cell_frame = tk.Frame(self.calendar_frame, 
                             bg="#0f3460",
                             relief=tk.RAISED,
                             bd=1)
        cell_frame.grid(row=row, column=col, padx=2, pady=2, sticky="nsew")
        
        # 設定格子大小
        self.calendar_frame.grid_rowconfigure(row, weight=1, minsize=120)
        self.calendar_frame.grid_columnconfigure(col, weight=1, minsize=120)
        
        # 檢查是否有圖片
        has_image = date_str in self.images
        has_memo = date_str in self.memos
        
        # 日期數字
        date_label = tk.Label(cell_frame, text=str(day),
                            font=("Arial", 14, "bold"),
                            bg="#0f3460", fg="#ffffff")
        date_label.pack(anchor=tk.NW, padx=5, pady=5)
        
        # 圖片或提示區域
        if has_image:
            # 載入並顯示縮圖
            image_path = self.images[date_str]
            if os.path.exists(image_path):
                try:
                    img = Image.open(image_path)
                    img.thumbnail((100, 70), Image.Resampling.LANCZOS)
                    photo = ImageTk.PhotoImage(img)
                    
                    img_label = tk.Label(cell_frame, image=photo, bg="#0f3460")
                    img_label.image = photo
                    img_label.pack(expand=True, fill=tk.BOTH, padx=3, pady=3)
                except:
                    self.show_placeholder(cell_frame)
            else:
                # 圖片檔案不存在
                del self.images[date_str]
                self.save_data(self.images, self.image_file)
                self.show_placeholder(cell_frame)
        else:
            self.show_placeholder(cell_frame)
        
        # 備忘錄指示器
        if has_memo:
            memo_indicator = tk.Label(cell_frame, text="📝",
                                    font=("Arial", 10),
                                    bg="#0f3460", fg="#00d9ff")
            memo_indicator.pack(side=tk.BOTTOM, anchor=tk.SE, padx=3, pady=3)
        
        # 今天的標記
        today = datetime.now().strftime("%Y-%m-%d")
        if date_str == today:
            cell_frame.config(bg="#e94560", relief=tk.SOLID, bd=2)
            date_label.config(bg="#e94560")
        
        # 點擊事件
        cell_frame.bind("<Button-1>", lambda e, d=date_str: self.select_date(d))
        date_label.bind("<Button-1>", lambda e, d=date_str: self.select_date(d))
    
    def show_placeholder(self, parent):
        """顯示佔位符"""
        placeholder = tk.Label(parent, text="🖼️\n點擊添加圖片",
                              font=("微軟正黑體", 9),
                              bg="#0f3460", fg="#666666")
        placeholder.pack(expand=True)
    
    def select_date(self, date_str):
        """選擇日期"""
        self.selected_date = date_str
        
        # 更新日期顯示
        dt = datetime.strptime(date_str, "%Y-%m-%d")
        display_text = dt.strftime("%Y年 %m月 %d日")
        self.date_display.config(text=display_text)
        
        # 載入備忘錄
        self.memo_text.delete(1.0, tk.END)
        if date_str in self.memos:
            self.memo_text.insert(1.0, self.memos[date_str])
        
        # 顯示圖片操作對話框
        self.show_image_dialog(date_str)
    
    def show_image_dialog(self, date_str):
        """顯示圖片操作對話框"""
        dialog = tk.Toplevel(self.root)
        dialog.title("圖片管理")
        dialog.geometry("500x400")
        dialog.configure(bg="#16213e")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # 標題
        title = tk.Label(dialog, text=f"📅 {date_str}",
                        font=("微軟正黑體", 14, "bold"),
                        bg="#16213e", fg="#ffffff")
        title.pack(pady=20)
        
        # 圖片預覽區
        preview_frame = tk.Frame(dialog, bg="#0f3460", width=400, height=250)
        preview_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        preview_frame.pack_propagate(False)
        
        preview_label = tk.Label(preview_frame, bg="#0f3460")
        preview_label.pack(expand=True)
        
        # 載入現有圖片
        if date_str in self.images and os.path.exists(self.images[date_str]):
            try:
                img = Image.open(self.images[date_str])
                img.thumbnail((380, 230), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                preview_label.config(image=photo)
                preview_label.image = photo
            except:
                preview_label.config(text="圖片載入失敗", fg="#e94560")
        else:
            preview_label.config(text="尚未設定圖片", 
                               font=("微軟正黑體", 12),
                               fg="#666666")
        
        # 按鈕區
        btn_frame = tk.Frame(dialog, bg="#16213e")
        btn_frame.pack(pady=20)
        
        def choose_image():
            file_path = filedialog.askopenfilename(
                title="選擇圖片",
                filetypes=[("圖片檔案", "*.png *.jpg *.jpeg *.gif *.bmp")]
            )
            if file_path:
                self.images[date_str] = file_path
                self.save_data(self.images, self.image_file)
                dialog.destroy()
                self.update_calendar()
        
        def remove_image():
            if date_str in self.images:
                del self.images[date_str]
                self.save_data(self.images, self.image_file)
                dialog.destroy()
                self.update_calendar()
        
        choose_btn = tk.Button(btn_frame, text="🖼️ 選擇圖片",
                              command=choose_image,
                              font=("微軟正黑體", 11, "bold"),
                              bg="#00d9ff", fg="#1a1a2e",
                              relief=tk.FLAT, padx=20, pady=10,
                              cursor="hand2")
        choose_btn.pack(side=tk.LEFT, padx=5)
        
        if date_str in self.images:
            remove_btn = tk.Button(btn_frame, text="🗑️ 移除圖片",
                                  command=remove_image,
                                  font=("微軟正黑體", 11, "bold"),
                                  bg="#e94560", fg="white",
                                  relief=tk.FLAT, padx=20, pady=10,
                                  cursor="hand2")
            remove_btn.pack(side=tk.LEFT, padx=5)
        
        close_btn = tk.Button(btn_frame, text="關閉",
                             command=dialog.destroy,
                             font=("微軟正黑體", 11),
                             bg="#0f3460", fg="white",
                             relief=tk.FLAT, padx=20, pady=10,
                             cursor="hand2")
        close_btn.pack(side=tk.LEFT, padx=5)
    
    def save_memo(self):
        """儲存備忘錄"""
        if not self.selected_date:
            messagebox.showwarning("提示", "請先選擇日期")
            return
        
        content = self.memo_text.get(1.0, tk.END).strip()
        if content:
            self.memos[self.selected_date] = content
            self.save_data(self.memos, self.memo_file)
            messagebox.showinfo("成功", "備忘錄已儲存")
            self.update_calendar()
        else:
            messagebox.showwarning("提示", "備忘錄內容不能為空")
    
    def delete_memo(self):
        """刪除備忘錄"""
        if not self.selected_date:
            messagebox.showwarning("提示", "請先選擇日期")
            return
        
        if self.selected_date in self.memos:
            if messagebox.askyesno("確認", "確定要刪除此備忘錄嗎？"):
                del self.memos[self.selected_date]
                self.save_data(self.memos, self.memo_file)
                self.memo_text.delete(1.0, tk.END)
                messagebox.showinfo("成功", "備忘錄已刪除")
                self.update_calendar()
        else:
            messagebox.showinfo("提示", "此日期沒有備忘錄")
    
    def prev_month(self):
        """上個月"""
        if self.current_date.month == 1:
            self.current_date = self.current_date.replace(year=self.current_date.year-1, month=12)
        else:
            self.current_date = self.current_date.replace(month=self.current_date.month-1)
        self.update_calendar()
    
    def next_month(self):
        """下個月"""
        if self.current_date.month == 12:
            self.current_date = self.current_date.replace(year=self.current_date.year+1, month=1)
        else:
            self.current_date = self.current_date.replace(month=self.current_date.month+1)
        self.update_calendar()
    
    def goto_today(self):
        """回到今天"""
        self.current_date = datetime.now()
        self.update_calendar()

def main():
    root = tk.Tk()
    app = ImageCalendarApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()