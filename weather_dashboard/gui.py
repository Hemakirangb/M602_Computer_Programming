import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
from io import BytesIO
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class WeatherGUI:

    def __init__(self, api, fav_manager):

        self.api = api
        self.fav_manager = fav_manager
        self.city = ""

        self.root = tk.Tk()
        self.root.title("Weather Dashboard")
        self.root.geometry("900x550")
        self.root.configure(bg="#1e1e2f")

        title = tk.Label(self.root,
                         text="Weather Dashboard",
                         font=("Segoe UI", 28, "bold"),
                         fg="white",
                         bg="#1e1e2f")
        title.pack(pady=10)

        # Search section
        search_frame = tk.Frame(self.root, bg="#1e1e2f")
        search_frame.pack(pady=10)

        self.city_entry = tk.Entry(search_frame, font=("Segoe UI", 12), width=20)
        self.city_entry.grid(row=0, column=0, padx=10)

        search_btn = tk.Button(search_frame,
                               text="Search",
                               command=self.search_weather,
                               bg="#4CAF50",
                               fg="white",
                               font=("Segoe UI",10,"bold"))
        search_btn.grid(row=0, column=1)

        fav_btn = tk.Button(search_frame,
                            text="Save Favorite",
                            command=self.save_favorite,
                            bg="#2196F3",
                            fg="white",
                            font=("Segoe UI",10))
        fav_btn.grid(row=0, column=2, padx=10)

        # Weather icon
        self.icon_label = tk.Label(self.root, bg="#1e1e2f")
        self.icon_label.pack(pady=5)

        # MAIN CONTENT FRAME (table + chart)
        content_frame = tk.Frame(self.root, bg="#1e1e2f")
        content_frame.pack(pady=15)

        # WEATHER TABLE
        card = tk.Frame(content_frame, bg="#2b2b3c", padx=25, pady=20)
        card.grid(row=0, column=0, padx=20)

        self.labels = {}

        fields = [
            ("📍 City", "city"),
            ("🌡 Temperature", "temperature"),
            ("💧 Humidity", "humidity"),
            ("💨 Wind Speed", "wind"),
            ("🌤 Condition", "description")
]

        for i, (title, key) in enumerate(fields):

            tk.Label(card,
                     text=title,
                     font=("Segoe UI", 13, "bold"),
                     fg="white",
                     bg="#2b2b3c").grid(row=i, column=0, sticky="w", pady=6)

            value = tk.Label(card,
                             text="-",
                             font=("Segoe UI", 13),
                             fg="#00e6e6",
                             bg="#2b2b3c")

            value.grid(row=i, column=1, padx=20)

            self.labels[key] = value

        # CHART FRAME (right side)
        self.chart_frame = tk.Frame(content_frame, bg="#1e1e2f")
        self.chart_frame.grid(row=0, column=1)

    def search_weather(self):

        city = self.city_entry.get()
        self.city = city

        data = self.api.get_current_weather(city)

        if data is None:
            messagebox.showerror("Error", "City not found")
            return

        self.labels["city"].config(text=data["city"])
        self.labels["temperature"].config(text=f"{data['temperature']} °C")
        self.labels["humidity"].config(text=f"{data['humidity']} %")
        self.labels["wind"].config(text=f"{data['wind']} m/s")
        self.labels["description"].config(text=data["description"].title())

        # Load weather icon
        try:
            icon_code = data["icon"]
            url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"

            response = requests.get(url)
            img = Image.open(BytesIO(response.content))
            img = img.resize((100, 100))

            icon = ImageTk.PhotoImage(img)

            self.icon_label.config(image=icon)
            self.icon_label.image = icon

        except:
            pass

        self.show_chart()

    def show_chart(self):

        temps, times = self.api.get_forecast(self.city)

        if temps is None:
            return

        # Clear previous chart
        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        fig = plt.Figure(figsize=(5,4), dpi=100)
        ax = fig.add_subplot(111)

        ax.plot(times, temps, marker="o", color="#4CAF50")

        ax.set_title("Temperature Forecast", fontsize=12)
        ax.set_xlabel("Time")
        ax.set_ylabel("Temperature (°C)")

        ax.tick_params(axis='x', rotation=45)

        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()

    def save_favorite(self):

        if self.city == "":
            return

        favorites = self.fav_manager.load_favorites()

        if self.city not in favorites:
            favorites.append(self.city)
            self.fav_manager.save_favorites(favorites)

            messagebox.showinfo("Saved", "City added to favorites")

    def run(self):
        self.root.mainloop()