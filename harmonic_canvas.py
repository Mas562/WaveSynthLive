import tkinter as tk
import math

class HarmonicCanvas:
    def __init__(self, root):
        self.root = root
        self.root.title("Harmonic Canvas — Визуальный синтезатор гармоник")
        self.root.geometry("900x600")
        self.root.resizable(False, False)

        # Параметры волн
        self.harmonics = []
        for i in range(5):
            self.harmonics.append({
                'freq': tk.DoubleVar(value=1.0 + i * 0.5),
                'amp': tk.DoubleVar(value=0.8 - i * 0.15),
                'phase': tk.DoubleVar(value=0.0),
                'active': tk.BooleanVar(value=(i < 3))
            })

        # Интерфейс
        control_frame = tk.Frame(root, bg="#1e1e2e", width=200)
        control_frame.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(control_frame, text="Harmonic Canvas", bg="#1e1e2e", fg="white", font=("Helvetica", 14, "bold")).pack(pady=10)

        self.wave_canvas = tk.Canvas(root, bg="#0a0a12", width=700, height=600, highlightthickness=0)
        self.wave_canvas.pack(side=tk.RIGHT)

        # Панели гармоник
        for i, h in enumerate(self.harmonics):
            frame = tk.LabelFrame(control_frame, text=f"Гармоника {i+1}", bg="#2d2d44", fg="white", padx=5, pady=5)
            frame.pack(pady=5, padx=10, fill=tk.X)

            tk.Checkbutton(frame, variable=h['active'], bg="#2d2d44", fg="white", selectcolor="#444", command=self.redraw).pack(anchor=tk.W)

            tk.Label(frame, text="Частота:", bg="#2d2d44", fg="lightgray").pack(anchor=tk.W)
            tk.Scale(frame, from_=0.1, to=5.0, resolution=0.1, orient=tk.HORIZONTAL,
                     variable=h['freq'], bg="#2d2d44", fg="white", highlightthickness=0, command=lambda _: self.redraw()).pack(fill=tk.X)

            tk.Label(frame, text="Амплитуда:", bg="#2d2d44", fg="lightgray").pack(anchor=tk.W)
            tk.Scale(frame, from_=0.0, to=1.0, resolution=0.05, orient=tk.HORIZONTAL,
                     variable=h['amp'], bg="#2d2d44", fg="white", highlightthickness=0, command=lambda _: self.redraw()).pack(fill=tk.X)

            tk.Label(frame, text="Фаза (π):", bg="#2d2d44", fg="lightgray").pack(anchor=tk.W)
            tk.Scale(frame, from_=0.0, to=2.0, resolution=0.1, orient=tk.HORIZONTAL,
                     variable=h['phase'], bg="#2d2d44", fg="white", highlightthickness=0, command=lambda _: self.redraw()).pack(fill=tk.X)

        # Кнопка перерисовки (на случай)
        tk.Button(control_frame, text="Обновить", command=self.redraw, bg="#4a4a8a", fg="white").pack(pady=10)

        self.time_offset = 0.0
        self.animate()

    def redraw(self):
        self.wave_canvas.delete("wave")

        width = 700
        height = 600
        center_y = height // 2
        scale_x = 0.03
        scale_y = 150

        points = []
        for x in range(width):
            t = x * scale_x + self.time_offset
            y_total = 0
            for h in self.harmonics:
                if h['active'].get():
                    freq = h['freq'].get()
                    amp = h['amp'].get()
                    phase = h['phase'].get() * math.pi
                    y_total += amp * math.sin(freq * t + phase)
            screen_y = center_y - y_total * scale_y
            points.append((x, screen_y))

        # Рисуем волну
        if len(points) > 1:
            self.wave_canvas.create_line(points, fill="#4af", width=2, smooth=True, tags="wave")

        # Оси
        self.wave_canvas.create_line(0, center_y, width, center_y, fill="#444", dash=(2, 4), tags="wave")

    def animate(self):
        self.time_offset += 0.05
        self.redraw()
        self.root.after(50, self.animate)

if __name__ == "__main__":
    root = tk.Tk()
    app = HarmonicCanvas(root)
    root.mainloop()