import tkinter as tk
from datetime import datetime

# -------------------------------
# CONFIGURATION
# -------------------------------
TARGET = datetime(2025, 11, 7, 23, 2, 0)   # target date/time
WINDOW_TITLE = "Countdown to PHYSICS TEST"
HEADER_TEXT = f"Target: {TARGET.strftime('%d %B %Y %I:%M %p')}"
REFRESH_RATE = 50   # ms

# -------------------------------
# FUNCTIONS
# -------------------------------
def update_timer():
    now = datetime.now()
    diff = TARGET - now
    total_seconds = int(diff.total_seconds())

    if total_seconds < 0:
        label.config(text="It's time to sleep", fg="red")
    else:
        days, remainder = divmod(total_seconds, 86400)   # 86400 sec = 1 day
        hours, remainder = divmod(remainder, 3600)
        minutes, seconds = divmod(remainder, 60)
        label.config(
            text=f"{days}d {hours:02}:{minutes:02}:{seconds:02}\n WORK EVERY WAKING HOUR-ELON MUSK"
        )

        if total_seconds < 3600:
            current_color = label.cget("fg")
            label.config(fg="red" if current_color == "orange" else "orange")
        else:
            label.config(fg="orange")

    # Call again
    root.after(REFRESH_RATE, update_timer)
root = tk.Tk()
root.title(WINDOW_TITLE)
root.attributes("-topmost", True)
root.geometry("420x220")

header = tk.Label(root, text=HEADER_TEXT, font=("Consolas", 14), fg="white", bg="black")
header.pack(fill="x", pady=5)

label = tk.Label(root, font=("Consolas", 18), fg="orange", bg="black")
label.pack(expand=True, fill="both")

update_timer()
root.mainloop()
