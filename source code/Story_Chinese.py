# -*- coding: utf-8 -*-
"""
Created on Tue Dec 16 10:39:11 2025

@author: user
"""

#%%

import tkinter as tk
import base64
from io import BytesIO
from tkinter import ttk
from PIL import Image, ImageTk
from pathlib import Path
from tkinter import messagebox, filedialog, simpledialog

from neutron_station import neutron_station
from cross_sections import cross_sections
from Target_Station_Experimental_Design import Target_Station_Experimental_Design
from prior_spectrum import prior_spectrum

"""Read the converted image and files"""
byte_data = base64.b64decode(neutron_station)
image_data = BytesIO(byte_data)


class InfoPopup(tk.Toplevel):
    """Scrollable text window"""
    def __init__(self, master, title, text):
        top = master.winfo_toplevel()
        super().__init__(top)
        self.title(title)
        self.geometry("400x500")
        self.transient(top)
        self.grab_set()       

        frame = ttk.Frame(self, padding=10)
        frame.pack(fill="both", expand=True)

        scrollbar = ttk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")

        txt = tk.Text(frame, wrap="word", yscrollcommand=scrollbar.set)
        txt.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=txt.yview)

        txt.insert("1.0", text)
        txt.config(state="disabled")  

        # --- Add a bottom “Confirm” button ---
        btns = ttk.Frame(self, padding=(0, 10, 0, 0))
        btns.pack(fill="x")

        ok_btn = ttk.Button(btns, text="確定", command=self.destroy)
        ok_btn.pack(side="right")

        # Enable closing with Enter / Esc
        self.bind("<Return>", lambda e: self.destroy())
        self.bind("<Escape>", lambda e: self.destroy())

        # Focus the button so users can press Enter immediately
        ok_btn.focus_set()


class StoryTab(tk.Frame):
    """
    A tab Frame compatible with ttk.Notebook
    """
    def __init__(self, parent):
        super().__init__(parent)

        # --- 讀取原始圖片 ---
        self.img_original = Image.open(image_data)
        self.orig_w, self.orig_h = self.img_original.size

        # 初始縮放比例（1.0=不縮放）
        self.scale = 1.0
        self.photo = None

        # --- UI：Canvas + 狀態列 ---
        self.canvas = tk.Canvas(self, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.status = ttk.Label(self, text="x=?, y=?", anchor="w")
        self.status.pack(fill="x")

        # 熱區：用「原始圖片座標」定義（縮放後會自動對應）
        self.hotspots = [
            {"rect": (887, 373, 943, 439), "title": "中子靶站", "text": """中子靶站

中子由迴旋加速器產生的質子撞擊鈹靶產生
中子活化實驗區域，使用特定材料經中子照射後產生活化，用以反推中子能譜
照射材料: Au-197, Fe-56, Al-27, Ni-58, Fe-54, Cu-63, Ti-48, Na-23, Co-59, S-32
照射時間: 6 hours
冷卻時間: 6 hours
"""},

            {"rect": (343, 161, 482, 265), "title": "樣品台", "text": """中子繞射儀樣品台

單光儀晶面間距d=3.35A
入射單光儀中子布拉格角14.25度，單光儀起飛角28.5度
(1)樣品台中子波長為何？
(2)你會選用何種活化材料進行量測？
(3)你會使用何種方法分析數據？為什麼？
"""},

            {"rect": (1118, 392, 1150, 445), "title": "中子靶站--儀器科學家","quiz": {
                "question": "請問放射性物質活度Bq的基本定義為？",
                "options": [
                    "放射性物質每秒衰變1次",
                    "單位質量(g)的放射性物質每秒衰變一次",
                    "單位質量(kg)的放射性物質每秒衰變一次"
                ],
                "answer": 0,  # 0-based
                "wrong_msg": "要不要再想一下...？"
            }, "text": """中子遮斷器的設計...要搭配導管和能譜...材質上必須...
什麼？你要問中子能譜的資料嗎？
我正忙呢！ 我先給你實驗表格
你先到靶站取得活化實驗材料
再到放射分析實驗室去請人幫忙量測活度
將活度資料與後續軟體計算結果放進我給你的表格與實驗資料夾中
""", "export_zip_3": True},

            {"rect": (234, 698, 284, 760), "title": "中子照相實驗站", "text": """暗場圖片拍完了...接下來...
中子照相還在準備中
照相需要事先申請
請晚點再過來
"""},

            {"rect": (504, 650, 597, 703), "title": "計算模擬實驗站","quiz": {
                "question": "請問對於一個有n個未知數的系統，若與未知數相關的方程式數目小於n，這個系統的解有何特性？",
                "options": [
                    "沒有解",
                    "有無限多組解",
                    "僅有一個解"
                ],
                "answer": 1,  # 0-based
                "wrong_msg": "要不要再想一下...？"
            }, "text": """準直儀要用McStas再多試幾種參數...
什麼？你需要MCNP？
但那是管制軟體，我不能給你...
只需要模擬結果是嗎？用途是...？
好的，要做實驗結果擬合的話，這些資料應該夠用
""", "export_zip_2": True},

            {"rect": (515, 102, 569, 163), "title": "中子繞射實驗站","quiz": {
                "question": "請問下列何者最符合放射性核種「半衰期」的定義？",
                "options": [
                    "母核種完全轉變為子核種所需要的時間",
                    "母核的數量減少為原來一半所需的時間",
                    "指核種在生物體內因代謝、排泄等作用，使其量減為原來一半所需的時間"
                ],
                "answer": 1,  # 0-based
                "wrong_msg": "要不要再想一下...？"
            }, "text": """實驗樣品需要的降溫條件...目前預約...
實驗還在準備中喔，
但我需要有人幫忙量測樣品台的中子波長和通量，
你可以幫忙嗎？
請到樣品台取得相關資訊，謝謝你！
"""},

            {"rect": (96, 91, 154, 145), "title": "資料庫與網路控管中心","quiz": {
                "question": "中子與原子核會產生多種核反應，有些反應有門檻能量，有些沒有，請問以下哪種反應沒有門檻能量？",
                "options": [
                    "(n,a) 反應",
                    "(n,p) 反應",
                    "(n,r) 反應"
                ],
                "answer": 2,  # 0-based
                "wrong_msg": "要不要再想一下...？"
            }, "text": """你需要IAEA的資料嗎...
網址在這裡：https://www-nds.iaea.org/exfor/endf.htm
要做中子活化反演能譜？
真是太棒了！
但資料庫數據很多
記得核反應和資料庫編號不要選錯。

對了，你真是個嚴謹勤奮的青年
看到你就像是看到以前的我
所以我給你一個簡易版的常用資源包吧
加油吧！
""", "export_zip_1": True},

            {"rect": (117, 200, 185, 259), "title": "放射分析實驗室",
             "quiz": {
                 "question": "請問中子活化的數學形式與以下哪個物理公式類似",
                 "options": [
                     "電容充放電 Q = CV(1-exp(-t1/RC)exp(-t2/RC)",
                     "牛頓第二定律公式 F = ma",
                     "質能互換 E = mC^2"
                 ],
                 "answer": 0,  # 0-based
                 "wrong_msg": "要不要再想一下...？"
             },
             "text": """要做核種分析是嗎？
需要一些時間...，
好了，這是你的樣品活度資料
材料與量測活度：
Au-197(1g)：31117.43 Bq
Fe-56(1g) ：13.69 Bq
Al-27(1g) ：32.59 Bq
Ni-58(5g) ：20.10 Bq
Fe-54(5g) ：3.93 Bq
Cu-63(50g)：0.14 Bq
Ti-48(50g)：158.34 Bq
Na-23(1g) ：712.27 Bq
Co-59(1g) ：10.36 Bq
S-23(1q)  ：21.86 Bq
"""}
        ]

        # 事件
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Motion>", self.on_move)
        self.bind("<Configure>", self.on_resize)

        # 先畫一次（用 after 讓 widget 尺寸初始化後再畫，避免一開始 1x1）
        self.after(50, self.redraw)

    def redraw(self):
        """依照目前視窗大小，縮放圖片並重畫"""
        self.canvas.delete("all")

        cw = max(1, self.canvas.winfo_width())
        ch = max(1, self.canvas.winfo_height())

        sx = cw / self.orig_w
        sy = ch / self.orig_h
        self.scale = min(sx, sy)

        new_w = max(1, int(self.orig_w * self.scale))
        new_h = max(1, int(self.orig_h * self.scale))
        img_resized = self.img_original.resize((new_w, new_h), Image.LANCZOS)
        self.photo = ImageTk.PhotoImage(img_resized)

        self.canvas.create_image(0, 0, anchor="nw", image=self.photo)


    def on_resize(self, event):
        # 只在這個 Frame 尺寸變動時重畫
        if event.widget is self:
            self.after_idle(self.redraw)

    def canvas_to_image_xy(self, cx, cy):
        """把 Canvas 座標轉回原始圖片座標"""
        ix = cx / self.scale
        iy = cy / self.scale
        return ix, iy

    def on_move(self, event):
        ix, iy = self.canvas_to_image_xy(event.x, event.y)
        self.status.config(text=f"canvas=({event.x}, {event.y})  image=({ix:.1f}, {iy:.1f})")

    def on_click(self, event):
        ix, iy = self.canvas_to_image_xy(event.x, event.y)

        for hs in self.hotspots:
            x1, y1, x2, y2 = hs["rect"]
            if x1 <= ix <= x2 and y1 <= iy <= y2:

                # 只有有 quiz 的熱區才先出題（最少改動：維持你原本用 simpledialog 的方式）
                if hs.get("quiz"):
                    q = hs["quiz"]
                    options_text = "\n".join([f"{i+1}. {opt}" for i, opt in enumerate(q["options"])])
                    ans = simpledialog.askinteger(
                        title=hs.get("title", "小測驗"),
                        prompt=f"{q['question']}\n\n{options_text}\n\n請輸入選項編號（1-{len(q['options'])}）：",
                        parent=self.winfo_toplevel(),
                        minvalue=1,
                        maxvalue=len(q["options"])
                    )

                    if ans is None:
                        return

                    if (ans - 1) != q["answer"]:
                        messagebox.showerror("答錯了", q.get("wrong_msg", "答案不正確，請再試一次。"),
                                             parent=self.winfo_toplevel())
                        return

                # 原本的彈窗
                popup = InfoPopup(self, hs.get("title", "提示"), hs["text"])
                self.wait_window(popup)  # <<< 關鍵：等使用者按「確定」關掉視窗

                # 命中此熱區時輸出 zip
                if hs.get("export_zip_1", False):
                    self.export_zip_1(default_name="IAEA_database.zip")
                if hs.get("export_zip_2", False):
                    self.export_zip_2(default_name="prior spectrum.zip")
                if hs.get("export_zip_3", False):
                    self.export_zip_3(default_name="Target Station_Experimental Design.zip")

                return


    def export_zip_1(self, default_name="texts.zip"):
        iaea_database = base64.b64decode(cross_sections)

        downloads = Path.home() / "Downloads"
        if not downloads.exists():
            downloads = Path.home() / "Documents"

        default_path = downloads / default_name

        out_path = filedialog.asksaveasfilename(
            title="輸出壓縮檔",
            initialdir=str(default_path.parent),
            initialfile=default_path.name,
            defaultextension=".zip",
            filetypes=[("ZIP files", "*.zip")],
        )
        if not out_path:
            return False

        Path(out_path).write_bytes(iaea_database)

        messagebox.showinfo(
            "完成",
            f"驗證成功。\n\n壓縮檔已輸出：\n{out_path}\n\n請自行解壓縮。",
           )

    def export_zip_2(self, default_name="texts.zip"):
        
        database_2 = base64.b64decode(prior_spectrum)
        downloads = Path.home() / "Downloads"

        if not downloads.exists():
            downloads = Path.home() / "Documents"

        default_path = downloads / default_name

        out_path = filedialog.asksaveasfilename(
            title="輸出壓縮檔",
            initialdir=str(default_path.parent),
            initialfile=default_path.name,
            defaultextension=".zip",
            filetypes=[("ZIP files", "*.zip")],

        )
        if not out_path:
            return False

        Path(out_path).write_bytes(database_2)

        messagebox.showinfo(
            "完成",
            f"驗證成功。\n\n壓縮檔已輸出：\n{out_path}\n\n請自行解壓縮。",

        )

    
    def export_zip_3(self, default_name="texts.zip"):
        
        database_3 = base64.b64decode(Target_Station_Experimental_Design)

        downloads = Path.home() / "Downloads"
        if not downloads.exists():
            downloads = Path.home() / "Documents"

        default_path = downloads / default_name

        out_path = filedialog.asksaveasfilename(
            title="輸出壓縮檔",
            initialdir=str(default_path.parent),
            initialfile=default_path.name,
            defaultextension=".zip",
            filetypes=[("ZIP files", "*.zip")],
              
        )
        if not out_path:
            return False

        Path(out_path).write_bytes(database_3)
        messagebox.showinfo(
            "完成",
            f"驗證成功。\n\n壓縮檔已輸出：\n{out_path}\n\n請自行解壓縮。",

        )


# -------------------------------------------------
# Standalone entry (for testing)
# -------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    root.title("熱中子科學站")
    root.geometry("900x650")
    tab = StoryTab(root)
    tab.pack(fill="both", expand=True)
    root.mainloop()
    








