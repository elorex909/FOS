import tkinter as tk
import math

COLOR_BG = "#0A0F1C"
COLOR_SIDEBAR = "#131A2D"
COLOR_CANVAS = "#050913"
COLOR_ACCENT = "#00F5FF"
COLOR_SEC = "#7E69FF"
COLOR_SUCCESS = "#00FFC8"
COLOR_WARN = "#FFB800"
COLOR_DANGER = "#FF4D7D"
COLOR_TEXT = "#F0F4FF"
COLOR_SUBTEXT = "#6C7A9C"
COLOR_GRID = "#0D1425"
FONT_HEAD = ("Segoe UI", 16, "bold")
FONT_BODY = ("Consolas", 11)


class ModernButton(tk.Frame):
    def __init__(self, parent, text, icon, command, primary=False):
        bg = COLOR_ACCENT if primary else COLOR_SIDEBAR
        fg = "#000000" if primary else COLOR_TEXT
        hover_bg = "#00E6FF" if primary else "#1A2342"

        super().__init__(parent, bg=COLOR_SIDEBAR, cursor="hand2", highlightthickness=1,
                         highlightbackground="#2A3655", highlightcolor="#2A3655")
        self.command = command
        self.primary = primary
        self.normal_bg = bg
        self.hover_bg = hover_bg

        self.content = tk.Frame(self, bg=bg, cursor="hand2")
        self.content.pack(fill="both", expand=True, padx=1, pady=1)

        self.lbl_icon = tk.Label(self.content, text=icon, bg=bg, fg=fg, font=("Segoe UI", 12), cursor="hand2")
        self.lbl_icon.pack(side="left", padx=(16, 8), pady=12)

        self.lbl_text = tk.Label(self.content, text=text, bg=bg, fg=fg,
                                 font=("Segoe UI", 11, "bold"), cursor="hand2")
        self.lbl_text.pack(side="left", padx=(0, 16), pady=12)

        self.bind("<Button-1>", self.execute)
        self.content.bind("<Button-1>", self.execute)
        self.lbl_icon.bind("<Button-1>", self.execute)
        self.lbl_text.bind("<Button-1>", self.execute)

        if not primary:
            self.bind("<Enter>", self.on_hover)
            self.bind("<Leave>", self.on_leave)
            self.content.bind("<Enter>", self.on_hover)
            self.content.bind("<Leave>", self.on_leave)
            self.lbl_icon.bind("<Enter>", self.on_hover)
            self.lbl_text.bind("<Enter>", self.on_hover)

    def execute(self, e=None):
        self.command()

    def on_hover(self, e):
        self.content.config(bg=self.hover_bg)
        self.lbl_icon.config(bg=self.hover_bg)
        self.lbl_text.config(bg=self.hover_bg)

    def on_leave(self, e):
        self.content.config(bg=self.normal_bg)
        self.lbl_icon.config(bg=self.normal_bg)
        self.lbl_text.config(bg=self.normal_bg)


class CyberCanvas(tk.Canvas):
    def __init__(self, parent):
        super().__init__(parent, bg=COLOR_CANVAS, highlightthickness=0)
        self.w = 900
        self.h = 600
        self.cx = self.w // 2
        self.cy = self.h // 2
        self.bind("<Configure>", self.resize)
        self.mode = "DISK"
        self.tasks = []
        self.disk_angle = 0

        self.tree_data = {
            0: {'p': (0, 0), 'v': [47], 'c': [1, 2]},
            1: {'p': (-200, 120), 'v': [23, 35], 'c': [3, 4]},
            2: {'p': (200, 120), 'v': [65, 89], 'c': [5, 6]},
            3: {'p': (-300, 240), 'v': [12, 18], 'c': []},
            4: {'p': (-100, 240), 'v': [29, 31], 'c': []},
            5: {'p': (100, 240), 'v': [52, 57], 'c': []},
            6: {'p': (300, 240), 'v': [76, 84], 'c': []}
        }

    def resize(self, e):
        self.w, self.h = e.width, e.height
        self.cx, self.cy = self.w // 2, self.h // 2
        self.refresh()

    def clear_anim(self):
        for t in self.tasks:
            self.after_cancel(t)
        self.tasks.clear()

    def set_mode(self, mode):
        self.clear_anim()
        self.mode = mode
        self.refresh()

    def refresh(self):
        self.delete("all")
        self.draw_grid()
        if self.mode == "DISK":
            self.draw_disk()
        else:
            self.draw_tree()

    def draw_grid(self):
        step = 40
        for x in range(0, self.w, step):
            self.create_line(x, 0, x, self.h, fill=COLOR_GRID, width=1)
        for y in range(0, self.h, step):
            self.create_line(0, y, self.w, y, fill=COLOR_GRID, width=1)

    def draw_disk(self):
        rx, ry = 200, 200

        for i in range(3, 0, -1):
            self.create_oval(self.cx - rx + i, self.cy - ry + i,
                             self.cx + rx + i, self.cy + ry + i,
                             outline="#0A1225", width=1)

        self.create_oval(self.cx - rx, self.cy - ry, self.cx + rx, self.cy + ry,
                         fill="#0D1425", outline="#1A2342", width=3)

        self.create_oval(self.cx - 40, self.cy - 40, self.cx + 40, self.cy + 40,
                         fill="#050913", outline=COLOR_ACCENT, width=2)
        self.create_oval(self.cx - 20, self.cy - 20, self.cx + 20, self.cy + 20,
                         fill="#131A2D", outline=COLOR_SEC, width=1)

        for i in range(20):
            a_deg = i * 18
            a_rad = math.radians(a_deg)
            x1 = self.cx + 40 * math.cos(a_rad)
            y1 = self.cy + 40 * math.sin(a_rad)
            x2 = self.cx + (rx - 10) * math.cos(a_rad)
            y2 = self.cy + (rx - 10) * math.sin(a_rad)
            self.create_line(x1, y1, x2, y2, fill="#1A2342", width=1)

            tx = self.cx + (rx - 25) * math.cos(math.radians(a_deg + 9))
            ty = self.cy + (rx - 25) * math.sin(math.radians(a_deg + 9))
            self.create_text(tx, ty, text=str(i), fill=COLOR_SUBTEXT,
                             font=("Consolas", 9, "bold"), tags="txt")

        self.draw_arm(self.disk_angle)

    def draw_arm(self, angle, color=COLOR_ACCENT):
        self.delete("arm")
        self.disk_angle = angle
        rad = math.radians(angle + 9)
        len_arm = 170

        px, py = self.cx - 250, self.cy + 150
        hx = self.cx + len_arm * math.cos(rad)
        hy = self.cy + len_arm * math.sin(rad)

        self.create_oval(px - 12, py - 12, px + 12, py + 12,
                         fill="#1A2342", outline=COLOR_ACCENT, width=2, tags="arm")

        self.create_line(px, py, hx, hy, width=6, fill="#1A2342", tags="arm")
        self.create_line(px, py, hx, hy, width=2, fill="#2A3655", tags="arm")

        glow_size = 10
        self.create_oval(hx - glow_size, hy - glow_size, hx + glow_size, hy + glow_size,
                         fill=color, outline=color, stipple="gray50", tags="arm")
        self.create_oval(hx - 6, hy - 6, hx + 6, hy + 6,
                         fill=color, outline="#FFFFFF", width=1, tags="arm")

        if color == COLOR_SUCCESS:
            self.create_line(hx, hy, self.cx, self.cy, fill=color,
                             dash=(3, 2), width=1, tags="arm")

    def highlight_sector(self, idx, color):
        self.delete("hl")
        start = idx * 18
        extent = 18

        for i in range(3, 0, -1):
            self.create_arc(self.cx - 190 - i, self.cy - 190 - i,
                            self.cx + 190 + i, self.cy + 190 + i,
                            start=-start - extent, extent=extent,
                            fill=color, outline="", stipple="gray25",
                            tags="hl")

        self.create_arc(self.cx - 190, self.cy - 190, self.cx + 190, self.cy + 190,
                        start=-start - extent, extent=extent,
                        fill=color, outline="", tags="hl")

        self.tag_lower("hl")
        self.draw_arm(idx * 18, color)

    def draw_tree(self, active=None, state_color=COLOR_ACCENT):
        self.delete("all")
        self.draw_grid()

        offset_y = 100

        for nid, d in self.tree_data.items():
            px, py = self.cx + d['p'][0], offset_y + d['p'][1]
            for cid in d['c']:
                cd = self.tree_data[cid]
                cx, cy = self.cx + cd['p'][0], offset_y + cd['p'][1]
                self.create_line(px, py + 25, cx, cy - 25, fill="#2A3655", width=3)
                self.create_line(px, py + 25, cx, cy - 25, fill=COLOR_SEC, width=1)

        for nid, d in self.tree_data.items():
            x, y = self.cx + d['p'][0], offset_y + d['p'][1]
            values = d['v']
            w = max(80, 20 + len(values) * 18)
            h = 40

            bg = "#131A2D"
            border = COLOR_ACCENT
            fg = COLOR_TEXT

            if nid == active:
                bg = state_color
                fg = "#000000"
                border = "#FFFFFF"

            self.create_rectangle(x - w / 2 + 2, y - h / 2 + 2, x + w / 2 + 2, y + h / 2 + 2,
                                  fill="#0A0F1C", outline="", tags="nodes")

            self.create_rectangle(x - w / 2, y - h / 2, x + w / 2, y + h / 2,
                                  fill=bg, outline=border, width=2, tags="nodes")

            text = " | ".join(map(str, values))
            self.create_text(x, y, text=text, fill=fg,
                             font=("Consolas", 11, "bold"), tags="nodes")

    def anim_disk_seq(self, target, cb):
        if self.mode != "DISK": return
        self.delete("hl")
        cb(f"SEQUENTIAL SCAN INITIATED - TARGET: {target}")

        def step(i):
            if i > 19: return
            color = COLOR_WARN
            status_msg = f"SCANNING - Sector {i}"

            if i == target:
                color = COLOR_SUCCESS
                status_msg = f"TARGET ACQUIRED - Sector {i}"

            self.highlight_sector(i, color)
            cb(status_msg)

            if i == target:
                cb(f"SEQUENTIAL SCAN COMPLETE - Data retrieved from Sector {i}")
            else:
                self.tasks.append(self.after(70, lambda: step(i + 1)))

        step(0)

    def anim_disk_hash(self, target, cb):
        if self.mode != "DISK": return
        self.delete("hl")
        idx = target % 20
        cb(f"HASH COMPUTATION - {target} % 20 = {idx}")

        self.create_text(self.cx, 50, text=f"HASH({target}) = {idx}",
                         fill=COLOR_ACCENT, font=("Consolas", 18, "bold"), tags="tmp")

        def finish():
            self.highlight_sector(idx, COLOR_SUCCESS)
            self.delete("tmp")
            cb(f"DIRECT ACCESS COMPLETE - Sector {idx} retrieved")

        self.tasks.append(self.after(1000, finish))

    def anim_tree(self, target, cb):
        if self.mode != "TREE": return
        cb(f"B-TREE TRAVERSAL - Query: {target}")

        def visit(curr):
            if curr is None: return
            self.draw_tree(active=curr, state_color=COLOR_WARN)
            vals = self.tree_data[curr]['v']

            if target in vals:
                self.tasks.append(self.after(800, lambda: [
                    self.draw_tree(active=curr, state_color=COLOR_SUCCESS),
                    cb(f"KEY FOUND - Node contains value {target}")
                ]))
                return

            if not self.tree_data[curr]['c']:
                self.tasks.append(self.after(800, lambda: [
                    self.draw_tree(active=curr, state_color=COLOR_DANGER),
                    cb("KEY NOT FOUND - End of branch reached")
                ]))
                return

            nxt = -1
            if target < vals[0]:
                nxt = self.tree_data[curr]['c'][0]
                cb(f"DESCENDING LEFT - {target} < {vals[0]}")
            elif target > vals[-1]:
                nxt = self.tree_data[curr]['c'][-1]
                cb(f"DESCENDING RIGHT - {target} > {vals[-1]}")
            elif len(self.tree_data[curr]['c']) > 1:
                nxt = self.tree_data[curr]['c'][1]
                cb(f"DESCENDING MIDDLE - {vals[0]} < {target} < {vals[1]}")

            self.tasks.append(self.after(800, lambda: visit(nxt)))

        visit(0)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("NEO-VISUALIZER PRO")
        self.geometry("1200x800")
        self.configure(bg=COLOR_BG)
        self.overrideredirect(True)
        self.center_window()

        self.x_offset = 0
        self.y_offset = 0

        self.setup_ui()
        self.setup_titlebar()

    def center_window(self):
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

    def setup_titlebar(self):
        bar = tk.Frame(self, bg=COLOR_SIDEBAR, height=40)
        bar.pack(side="top", fill="x")
        bar.bind("<Button-1>", self.start_move)
        bar.bind("<B1-Motion>", self.do_move)

        title_frame = tk.Frame(bar, bg=COLOR_SIDEBAR)
        title_frame.pack(side="left", padx=20)

        tk.Label(title_frame, text="◆", bg=COLOR_SIDEBAR, fg=COLOR_ACCENT,
                 font=("Segoe UI", 12)).pack(side="left", padx=(0, 8))
        tk.Label(title_frame, text="NEO-VISUALIZER PRO", bg=COLOR_SIDEBAR, fg=COLOR_TEXT,
                 font=("Segoe UI", 10, "bold")).pack(side="left")

        controls = tk.Frame(bar, bg=COLOR_SIDEBAR)
        controls.pack(side="right", padx=5)

        btn_min = tk.Label(controls, text="─", bg=COLOR_SIDEBAR, fg=COLOR_SUBTEXT,
                           font=("Arial", 12), width=3, cursor="hand2")
        btn_min.pack(side="left")
        btn_min.bind("<Button-1>", lambda e: self.state('iconic'))
        btn_min.bind("<Enter>", lambda e: btn_min.config(bg="#2A3655", fg=COLOR_TEXT))
        btn_min.bind("<Leave>", lambda e: btn_min.config(bg=COLOR_SIDEBAR, fg=COLOR_SUBTEXT))

        btn_close = tk.Label(controls, text="✕", bg=COLOR_SIDEBAR, fg=COLOR_SUBTEXT,
                             font=("Arial", 12), width=3, cursor="hand2")
        btn_close.pack(side="left")
        btn_close.bind("<Button-1>", lambda e: self.destroy())
        btn_close.bind("<Enter>", lambda e: btn_close.config(bg=COLOR_DANGER, fg="white"))
        btn_close.bind("<Leave>", lambda e: btn_close.config(bg=COLOR_SIDEBAR, fg=COLOR_SUBTEXT))

    def start_move(self, e):
        self.x_offset = e.x
        self.y_offset = e.y

    def do_move(self, e):
        x = e.x_root - self.x_offset
        y = e.y_root - self.y_offset
        self.geometry(f"+{x}+{y}")

    def setup_ui(self):
        main_container = tk.Frame(self, bg=COLOR_BG)
        main_container.pack(fill="both", expand=True, padx=2, pady=2)

        sidebar = tk.Frame(main_container, bg=COLOR_SIDEBAR, width=260)
        sidebar.pack(side="left", fill="y", padx=(0, 2))
        sidebar.pack_propagate(False)

        header = tk.Frame(sidebar, bg=COLOR_SIDEBAR, height=80)
        header.pack(fill="x", pady=(0, 10))
        header.pack_propagate(False)

        tk.Label(header, text="VISUALIZATION", bg=COLOR_SIDEBAR, fg=COLOR_SUBTEXT,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=20, pady=(25, 5))
        tk.Label(header, text="MODULES", bg=COLOR_SIDEBAR, fg=COLOR_TEXT,
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=20)

        nav_frame = tk.Frame(sidebar, bg=COLOR_SIDEBAR)
        nav_frame.pack(fill="x", padx=10, pady=10)

        self.btn_disk = ModernButton(nav_frame, "STORAGE DISK", "💾", lambda: self.switch_mode("DISK"), primary=True)
        self.btn_disk.pack(fill="x", pady=8)
        self.btn_tree = ModernButton(nav_frame, "B-TREE INDEX", "🌳", lambda: self.switch_mode("TREE"), primary=False)
        self.btn_tree.pack(fill="x", pady=8)

        control_frame = tk.Frame(sidebar, bg=COLOR_SIDEBAR)
        control_frame.pack(fill="x", padx=15, pady=20)

        tk.Label(control_frame, text="QUERY CONTROLS", bg=COLOR_SIDEBAR, fg=COLOR_SUBTEXT,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 10))

        input_container = tk.Frame(control_frame, bg="#1A2342", highlightthickness=1,
                                   highlightbackground="#2A3655")
        input_container.pack(fill="x", pady=(0, 15))

        tk.Label(input_container, text="TARGET ID", bg="#1A2342", fg=COLOR_SUBTEXT,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w", padx=12, pady=(8, 0))

        self.entry = tk.Entry(input_container, bg="#1A2342", fg=COLOR_TEXT,
                              insertbackground=COLOR_ACCENT, bd=0, font=("Consolas", 13),
                              justify="center")
        self.entry.pack(fill="x", padx=12, pady=(2, 12), ipady=4)
        self.entry.insert(0, "0")

        self.action_box = tk.Frame(control_frame, bg=COLOR_SIDEBAR)
        self.action_box.pack(fill="x")

        content = tk.Frame(main_container, bg=COLOR_CANVAS)
        content.pack(side="right", fill="both", expand=True)

        header_content = tk.Frame(content, bg=COLOR_CANVAS, height=60)
        header_content.pack(fill="x", padx=30, pady=20)
        header_content.pack_propagate(False)

        self.header_lbl = tk.Label(header_content, text="STORAGE DISK VISUALIZATION",
                                   bg=COLOR_CANVAS, fg=COLOR_TEXT, font=FONT_HEAD)
        self.header_lbl.pack(side="left")

        self.canvas = CyberCanvas(content)
        self.canvas.pack(fill="both", expand=True, padx=30, pady=(0, 20))

        status_bar = tk.Frame(content, bg="#0A0F1C", height=35)
        status_bar.pack(fill="x", side="bottom")
        status_bar.pack_propagate(False)

        self.status_bar = tk.Label(status_bar, text="SYSTEM READY - AWAITING COMMANDS",
                                   bg="#0A0F1C", fg=COLOR_SUCCESS, font=("Consolas", 10),
                                   anchor="w", padx=20)
        self.status_bar.pack(fill="both", expand=True)

        self.switch_mode("DISK")

    def get_val(self):
        try:
            return int(self.entry.get())
        except:
            return 47

    def log(self, msg):
        self.status_bar.config(text=msg)

    def switch_mode(self, mode):
        self.canvas.set_mode(mode)

        self.btn_disk.primary = (mode == "DISK")
        self.btn_tree.primary = (mode == "TREE")

        for w in self.action_box.winfo_children():
            w.destroy()

        if mode == "DISK":
            self.header_lbl.config(text="STORAGE DISK VISUALIZATION")
            self.add_action_btn("SEQUENTIAL SCAN", lambda: self.canvas.anim_disk_seq(self.get_val() % 20, self.log))
            self.add_action_btn("HASH DIRECT ACCESS", lambda: self.canvas.anim_disk_hash(self.get_val(), self.log))
        else:
            self.header_lbl.config(text="B-TREE INDEX VISUALIZATION")
            self.add_action_btn("EXECUTE SEARCH", lambda: self.canvas.anim_tree(self.get_val(), self.log))

    def add_action_btn(self, text, command):
        btn_frame = tk.Frame(self.action_box, bg=COLOR_SIDEBAR, cursor="hand2")
        btn_frame.pack(fill="x", pady=6)

        btn = tk.Label(btn_frame, text=text, bg=COLOR_SEC, fg="#000000",
                       font=("Segoe UI", 10, "bold"), cursor="hand2")
        btn.pack(fill="x", ipady=10)

        btn.bind("<Button-1>", lambda e: command())
        btn_frame.bind("<Button-1>", lambda e: command())

        btn.bind("<Enter>", lambda e: btn.config(bg="#8D7AFF"))
        btn.bind("<Leave>", lambda e: btn.config(bg=COLOR_SEC))


if __name__ == "__main__":
    app = App()
    app.mainloop()