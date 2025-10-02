import tkinter as tk
from weather_api import get_weather

def create_app():
    # Main window
    root = tk.Tk()
    root.title("Weather Map App")
    root.geometry("400x300")
    root.configure(bg="#87CEFA")  # Sky blue background 🌤️

    # Title
    title_label = tk.Label(root, text="🌎 Weather Map App 🌎",
                           font=("Helvetica", 16, "bold"), bg="#87CEFA", fg="navy")
    title_label.pack(pady=10)

    # City input
    city_label = tk.Label(root, text="Enter City:", font=("Arial", 12), bg="#87CEFA")
    city_label.pack()

    city_entry = tk.Entry(root, font=("Arial", 12), width=20, justify="center")
    city_entry.pack(pady=5)

    # Result label
    result_label = tk.Label(root, text="", font=("Arial", 12), bg="#87CEFA", fg="black", justify="center")
    result_label.pack(pady=10)

    # Functions
    def show_weather():
        city = city_entry.get()
        weather = get_weather(city)

        if "error" in weather:
            result_label.config(text=weather["error"], fg="red")
        else:
            result_label.config(
                text=f"📍 City: {weather['city']}\n"
                     f"🌡 Temp: {weather['temperature']}°C\n"
                     f"⛅ Condition: {weather['description']}",
                fg="black"
            )

    def exit_app():
        root.destroy()

    # Buttons
    button_frame = tk.Frame(root, bg="#87CEFA")
    button_frame.pack(pady=15)

    get_button = tk.Button(button_frame, text="Get Weather", command=show_weather,
                           font=("Arial", 12), bg="lightgreen", fg="black", width=12)
    get_button.grid(row=0, column=0, padx=10)

    exit_button = tk.Button(button_frame, text="Exit", command=exit_app,
                            font=("Arial", 12), bg="red", fg="white", width=8)
    exit_button.grid(row=0, column=1)

    return root
