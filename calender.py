import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkcalendar import Calendar
import json
import os
from datetime import datetime
from PIL import Image, ImageTk

class CalendarMemoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("日曆備忘錄")
        self.root.geometry("1100x700")
        self.root.configure(bg="#f0f0f0")
        
        # 資料檔案路徑
        self.memo_file = "memos.json"
        self.config_file = "config.json"
        self.memos = self.load_memos()
        self.current_bg_image = None
        self.bg_label = None
        
        # 載入配置
        self.load_config()
        
        # 建立UI
        self.create_widgets()
        
    def load_memos(self):
        """載入備忘錄資料"""
        if os.path.exists(self.memo_file):
            try:
                with open(self.memo_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_memos(self):
        """儲存備忘錄資料"""
        with open(self.memo_file, 'w', encoding='utf-8') as f:
            json.dump(self.memos, f, ensure_ascii=False, indent=2)
    
    def load_config(self):
        """載入配置"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    self.current_bg_image = config.get('background_image')
            except:
                pass
    
    def save_config(self):
        """儲存配置"""
        config = {'background_image': self.current_bg_image}
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2)
    
    def create_widgets(self):
        """建立UI元件"""
        # 主容器
        main_container = tk.Frame(self.root, bg="#f0f0f0")
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # 頂部工具列
        toolbar = tk.Frame(main_container, bg="#2c3e50", height=50)
        toolbar.pack(fill=tk.X, pady=(0, 10))
        
        title_label = tk.Label(toolbar, text="📅 日曆備忘錄", 
                              font=("微軟正黑體", 16, "bold"),
                              bg="#2c3e50", fg="white")
        title_label.pack(side=tk.LEFT, padx=20, pady=10)
        
        # 切換背景圖片按鈕
        bg_btn = tk.Button(toolbar, text="🎨 選擇圖片", 
                          command=self.change_background,
                          font=("微軟正黑體", 10),
                          bg="#3498db", fg="white",
                          relief=tk.FLAT, padx=15, pady=5,
                          cursor="hand2")
        bg_btn.pack(side=tk.RIGHT, padx=10, pady=10)
        
        # 清除背景按鈕
        clear_bg_btn = tk.Button(toolbar, text="❌ 清除圖片", 
                                command=self.clear_background,
                                font=("微軟正黑體", 10),
                                bg="#e74c3c", fg="white",
                                relief=tk.FLAT, padx=15, pady=5,
                                cursor="hand2")
        clear_bg_btn.pack(side=tk.RIGHT, padx=5, pady=10)
        
        # 內容區域（三欄分割）
        content_frame = tk.Frame(main_container, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # 左側：日曆
        left_frame = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        cal_title = tk.Label(left_frame, text="選擇日期", 
                            font=("微軟正黑體", 12, "bold"),
                            bg="white")
        cal_title.pack(pady=10)
        
        # 日曆元件
        self.calendar = Calendar(left_frame, selectmode='day',
                                year=datetime.now().year,
                                month=datetime.now().month,
                                day=datetime.now().day,
                                font=("微軟正黑體", 10),
                                background="#3498db",
                                foreground="white",
                                selectbackground="#e74c3c",
                                selectforeground="white")
        self.calendar.pack(pady=20, padx=20)
        
        # 日期選擇按鈕
        select_btn = tk.Button(left_frame, text="查看此日期備忘錄",
                              command=self.show_memo_for_date,
                              font=("微軟正黑體", 11),
                              bg="#27ae60", fg="white",
                              relief=tk.FLAT, padx=20, pady=8,
                              cursor="hand2")
        select_btn.pack(pady=10)
        
        # 中間：備忘錄
        middle_frame = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=2)
        middle_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # 右側：裝飾圖片
        right_frame = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        memo_title = tk.Label(middle_frame, text="📝 備忘錄", 
                             font=("微軟正黑體", 12, "bold"),
                             bg="white")
        memo_title.pack(pady=10)
        
        # 當前選擇的日期顯示
        self.date_label = tk.Label(middle_frame, text="", 
                                   font=("微軟正黑體", 10),
                                   bg="white", fg="#7f8c8d")
        self.date_label.pack()
        
        # 備忘錄文字框
        text_frame = tk.Frame(middle_frame, bg="white")
        text_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.memo_text = tk.Text(text_frame, 
                                font=("微軟正黑體", 10),
                                wrap=tk.WORD,
                                yscrollcommand=scrollbar.set,
                                relief=tk.FLAT,
                                bg="#ecf0f1",
                                padx=10, pady=10)
        self.memo_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.memo_text.yview)
        
        # 按鈕區域
        btn_frame = tk.Frame(middle_frame, bg="white")
        btn_frame.pack(pady=15)
        
        save_btn = tk.Button(btn_frame, text="💾 儲存備忘錄",
                            command=self.save_memo,
                            font=("微軟正黑體", 10),
                            bg="#2ecc71", fg="white",
                            relief=tk.FLAT, padx=20, pady=8,
                            cursor="hand2")
        save_btn.pack(side=tk.LEFT, padx=5)
        
        delete_btn = tk.Button(btn_frame, text="🗑️ 刪除備忘錄",
                              command=self.delete_memo,
                              font=("微軟正黑體", 10),
                              bg="#e74c3c", fg="white",
                              relief=tk.FLAT, padx=20, pady=8,
                              cursor="hand2")
        delete_btn.pack(side=tk.LEFT, padx=5)
        
        # 右側裝飾圖片區域
        pic_title = tk.Label(right_frame, text="🖼️ 裝飾圖片", 
                            font=("微軟正黑體", 12, "bold"),
                            bg="white")
        pic_title.pack(pady=10)
        
        # 圖片顯示框架
        self.image_frame = tk.Frame(right_frame, bg="#ecf0f1", relief=tk.SUNKEN, bd=2)
        self.image_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # 圖片標籤（用於顯示圖片）
        self.image_label = tk.Label(self.image_frame, bg="#ecf0f1", 
                                   text="點擊下方按鈕\n選擇圖片",
                                   font=("微軟正黑體", 11),
                                   fg="#7f8c8d")
        self.image_label.pack(fill=tk.BOTH, expand=True)
        
        # 圖片控制按鈕
        pic_btn_frame = tk.Frame(right_frame, bg="white")
        pic_btn_frame.pack(pady=15)
        
        # 設定初始圖片（如果有的話）
        if self.current_bg_image and os.path.exists(self.current_bg_image):
            self.display_image(self.current_bg_image)
    
    def show_memo_for_date(self):
        """顯示選擇日期的備忘錄"""
        selected_date = self.calendar.get_date()
        self.date_label.config(text=f"日期：{selected_date}")
        
        # 載入該日期的備忘錄
        if selected_date in self.memos:
            self.memo_text.delete(1.0, tk.END)
            self.memo_text.insert(1.0, self.memos[selected_date])
        else:
            self.memo_text.delete(1.0, tk.END)
            self.memo_text.insert(1.0, f"這天還沒有備忘錄\n\n您可以在這裡記錄 {selected_date} 的事項...")
    
    def save_memo(self):
        """儲存備忘錄"""
        selected_date = self.calendar.get_date()
        memo_content = self.memo_text.get(1.0, tk.END).strip()
        
        if memo_content:
            self.memos[selected_date] = memo_content
            self.save_memos()
            messagebox.showinfo("成功", f"{selected_date} 的備忘錄已儲存！")
        else:
            messagebox.showwarning("警告", "備忘錄內容不能為空！")
    
    def delete_memo(self):
        """刪除備忘錄"""
        selected_date = self.calendar.get_date()
        
        if selected_date in self.memos:
            if messagebox.askyesno("確認刪除", f"確定要刪除 {selected_date} 的備忘錄嗎？"):
                del self.memos[selected_date]
                self.save_memos()
                self.memo_text.delete(1.0, tk.END)
                self.date_label.config(text="")
                messagebox.showinfo("成功", "備忘錄已刪除！")
        else:
            messagebox.showinfo("提示", "此日期沒有備忘錄")
    
    def change_background(self):
        """更換裝飾圖片"""
        file_path = filedialog.askopenfilename(
            title="選擇裝飾圖片",
            filetypes=[("圖片檔案", "*.png *.jpg *.jpeg *.gif *.bmp")]
        )
        
        if file_path:
            self.display_image(file_path)
            self.current_bg_image = file_path
            self.save_config()
    
    def display_image(self, image_path):
        """顯示裝飾圖片"""
        try:
            # 載入圖片
            img = Image.open(image_path)
            
            # 獲取圖片框架的大小
            self.image_frame.update()
            frame_width = self.image_frame.winfo_width()
            frame_height = self.image_frame.winfo_height()
            
            # 如果框架大小還沒確定，使用預設值
            if frame_width <= 1:
                frame_width = 280
            if frame_height <= 1:
                frame_height = 580
            
            # 計算縮放比例（保持圖片比例）
            img_width, img_height = img.size
            scale = min(frame_width / img_width, frame_height / img_height)
            new_width = int(img_width * scale * 0.95)  # 留一點邊距
            new_height = int(img_height * scale * 0.95)
            
            # 調整圖片大小
            img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            photo = ImageTk.PhotoImage(img)
            
            # 更新圖片標籤
            self.image_label.config(image=photo, text="")
            self.image_label.image = photo  # 保持引用
            
        except Exception as e:
            messagebox.showerror("錯誤", f"無法載入圖片：{str(e)}")
    
    def clear_background(self):
        """清除裝飾圖片"""
        self.image_label.config(image="", text="點擊下方按鈕\n選擇圖片")
        self.current_bg_image = None
        self.save_config()
        messagebox.showinfo("成功", "裝飾圖片已清除！")

def main():
    root = tk.Tk()
    app = CalendarMemoApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()