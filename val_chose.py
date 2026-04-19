import tkinter as tk
from tkinter import messagebox
import pyautogui
import time
from PIL import Image, ImageTk

pyautogui.FAILSAFE = True  # 좌상단으로 마우스 이동 시 즉시 중단

# ---------------- 좌표 ----------------
pick_points = {
    "gekko": (97, 454),
    "neon": (232, 451),
    "deadlock": (395, 455),
    "reyna": (526, 460),
    "raze": (92, 608),
    "vyse": (256, 577),
    "viper": (381, 596),
    "breach": (524, 594),
    "brimstone": (218, 710),
    "veto": (255, 727),
    "cypher": (401, 744),
    "sage": (503, 729),
    "sova": (120, 838),
    "skye": (254, 839),
    "astra": (384, 838),
    "iso": (514, 850),
    "omen": (109, 986),
    "yoru": (257, 976),
    "waylay": (416, 985),
    "jett": (482, 986),
    "chamber": (113, 1111),
    "kay/o": (251, 1126),
    "clove": (373, 1124),
    "killjoy": (488, 1113),
    "tejo": (79, 1189),
    "fade": (255, 1197),
    "nyx": (382, 1192),
    "harbor": (500, 1192),
}

LOCK_POINT = (1274, 1008)

names = [
    "gekko", "neon", "deadlock", "reyna",
    "raze", "vyse", "viper", "breach",
    "brimstone", "veto", "cypher", "sage",
    "sova", "skye", "astra", "iso",
    "omen", "yoru", "waylay", "jett",
    "chamber", "kay/o", "clove", "killjoy",
    "tejo", "fade", "nyx", "harbor"
]

# ---------------- 클릭 로직 ----------------
def reliable_click(x, y):
    pyautogui.moveTo(x, y, duration=0)  # 즉시 이동
    time.sleep(0.01)                    # 위치 안정화
    pyautogui.mouseDown()
    time.sleep(0.01)                    # 눌림 유지
    pyautogui.mouseUp()
    time.sleep(0.05)                    # 요청사항: 고정 0.05초 대기

selected_agent = None

def select_agent(agent_name):
    global selected_agent
    selected_agent = agent_name
    status_var.set(f"선택됨: {agent_name}")

def start_pick(repeat=10):
    if not selected_agent:
        messagebox.showwarning("경고", "먼저 요원을 선택하세요!")
        return
    if selected_agent not in pick_points:
        messagebox.showwarning("경고", f"좌표 없음: {selected_agent}")
        return

    ax, ay = pick_points[selected_agent]
    lx, ly = LOCK_POINT

    status_var.set(f"실행중: {selected_agent}")
    window.update()

    for _ in range(repeat):
        reliable_click(ax, ay)
        reliable_click(lx, ly)

    status_var.set("완료!")
    window.update()

# ---------------- UI ----------------
window = tk.Tk()
window.title("valorant")
window.geometry("1000x600+100+750")
window.resizable(True, True)

# 상단 고정
tk.Label(window, text="칼픽 원하는 요원 선택", font=("맑은 고딕", 16)).pack(pady=10)

top_bar = tk.Frame(window)
top_bar.pack(fill="x", pady=6)

status_var = tk.StringVar(value="선택된 요원: 없음")
tk.Label(top_bar, textvariable=status_var, font=("맑은 고딕", 12)).pack(side="left", padx=10)

tk.Button(
    top_bar,
    text="시작",
    font=("맑은 고딕", 12, "bold"),
    width=10,
    command=lambda: start_pick(repeat=10)  # 즉시 실행, 10회
).pack(side="right", padx=10)

# 스크롤 영역 (요원 버튼만)
scroll_wrap = tk.Frame(window)
scroll_wrap.pack(fill="both", expand=True)

canvas = tk.Canvas(scroll_wrap, highlightthickness=0)
v_scroll = tk.Scrollbar(scroll_wrap, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=v_scroll.set)

v_scroll.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)

grid_frame = tk.Frame(canvas)
grid_window = canvas.create_window((0, 0), window=grid_frame, anchor="nw")

def _on_frame_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

def _on_canvas_configure(event):
    canvas.itemconfig(grid_window, width=event.width)

grid_frame.bind("<Configure>", _on_frame_configure)
canvas.bind("<Configure>", _on_canvas_configure)

def _on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)

# 요원 버튼 그리드
COLS = 4
imgs = []  # 이미지 참조 유지

for i, agent in enumerate(names):
    r = i // COLS
    c = i % COLS

    img = Image.open(f"images/{i+1}.webp").resize((128, 128))
    tk_img = ImageTk.PhotoImage(img)
    imgs.append(tk_img)

    tk.Button(
        grid_frame,
        image=tk_img,
        command=lambda a=agent: select_agent(a)
    ).grid(row=r, column=c, padx=8, pady=8)

window.mainloop()
