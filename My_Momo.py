import tkinter as tk
import random
import webbrowser
from datetime import date
from PIL import Image, ImageTk, ImageSequence

# -----------------------------
# CONFIG
# -----------------------------
REUNION_DATE = date(2026, 4, 19)

MESSAGES = [
    "Can't wait to hear this classic from you: Aha Tamatar Bade Majedar... 🍅❤️",
    "Can't wait to sing this classic for you: Chhan Chhan Chhan Mani Mau Majhi kiti Gori Gori Pan 🤗",
    "I miss you more than words can say ❤️",
    "Germany feels empty without you 🥺",
    "Every day without you feels incomplete 💔",
    "Come back soon, my love 💕",
    "I can’t wait to hug you again 🤗",
    "You’re always on my mind 💭❤️",
    "Distance means nothing when you mean everything 🌍❤️",
    "This always reminds me of you 🎶❤️",
    "Come soon na 🥺", 
    "जर कोणी दुसरे पाहत असेल तर त्यांना एक request: माज्या बायको ला लवकरात लवकर परत पाठवून देणे....please🥺"
]

SONG_LINK_1 = "https://www.youtube.com/watch?v=7fsme4Nn6yw"
SONG_LINK_2 = "https://www.youtube.com/watch?v=wEO4Dxl882A"

DISTANCE_TEXT = "We are ~6500 km apart 🌍\nBut my heart is always with you ❤️"

# -----------------------------
# TYPING EFFECT
# -----------------------------
def type_text(text, i=0):
    if i <= len(text):
        text_display.config(text=text[:i])
        root.after(30, type_text, text, i+1)

# -----------------------------
# FUNCTIONS
# -----------------------------
def show_message():
    msg = random.choice(MESSAGES)
    type_text(msg)

def show_countdown():
    today = date.today()
    days_left = (REUNION_DATE - today).days
    if days_left >= 0:
        msg = f"{days_left} days until I see you again ❤️"
    else:
        msg = "You're already back with me ❤️🥰"
    type_text(msg)

def show_distance():
    type_text(DISTANCE_TEXT)

def send_hug():
    type_text("🤗 Hug sent from Germany to India 🇩🇪➡️🇮🇳❤️")

def play_song_1():
    type_text("Playing our song… close your eyes and think of me ❤️🎶")
    webbrowser.open(SONG_LINK_1)

def play_song_2():
    type_text("Kaha Tum Chale Gaye..... ❤️🎶")
    webbrowser.open(SONG_LINK_2)

# -----------------------------
# UI SETUP
# -----------------------------
root = tk.Tk()
root.title("For My Mau 💕")
root.geometry("480x700")
root.configure(bg="#ffe6f0")

title = tk.Label(
    root,
    text="     ❤️❤️❤️ Miss You Momo 🥺       ❤️❤️❤️",
    font=("Helvetica", 26, "bold"),
    bg="#f7c2d7"
)
title.pack(pady=10)

# -----------------------------
# IMAGES + MESSAGE BOX FRAME
# -----------------------------
content_frame = tk.Frame(root, bg="#ffe6f0")
content_frame.pack(pady=10)

# Left Image
img1_path = r"C:\Users\k.kolas\Desktop\Piu\2.png"
img1 = Image.open(img1_path).resize((100, 150))
img1_tk = ImageTk.PhotoImage(img1)
label_img1 = tk.Label(content_frame, image=img1_tk, bg="#ffe6f0")
label_img1.pack(side="left", padx=5)

# Message Box
text_display = tk.Label(
    content_frame,
    text="",
    wraplength=250,
    font=("Helvetica", 12),
    bg="#fff0f5",
    width=50,
    height=8,
    relief="ridge",
    bd=2
)
text_display.pack(side="left", padx=5)

# Right Image
img2_path = r"C:\Users\k.kolas\Desktop\Piu\1.png"
img2 = Image.open(img2_path).resize((100, 150))
img2_tk = ImageTk.PhotoImage(img2)
label_img2 = tk.Label(content_frame, image=img2_tk, bg="#ffe6f0")
label_img2.pack(side="left", padx=5)

# -----------------------------
# GIF BELOW MESSAGE BOX
# -----------------------------
gif_path = r"C:\Users\k.kolas\Desktop\Piu\mocha-crying.gif"
gif = Image.open(gif_path)
frames = [ImageTk.PhotoImage(frame.copy().convert("RGBA")) for frame in ImageSequence.Iterator(gif)]

image_label = tk.Label(root, bg="#ffe6f0")
image_label.pack(pady=10)

def animate(ind=0):
    frame = frames[ind]
    image_label.config(image=frame)
    ind += 1
    if ind == len(frames):
        ind = 0
    root.after(100, animate, ind)

animate()

# -----------------------------
# BUTTONS
# -----------------------------
btn_frame = tk.Frame(root, bg="#ffe6f0")
btn_frame.pack(pady=10)

def create_button(text, command):
    return tk.Button(
        btn_frame,
        text=text,
        command=command,
        width=24,
        pady=6,
        bg="#ffb6c1",
        activebackground="#ff69b4",
        relief="flat"
    )

create_button("💌 I miss you", show_message).pack(pady=5)
create_button("⏳ Countdown", show_countdown).pack(pady=5)
create_button("🌍 Distance", show_distance).pack(pady=5)
create_button("🤗 Send Hug", send_hug).pack(pady=5)
create_button("🎵 Play OUR song 💖", play_song_1).pack(pady=5)
create_button("🎵 Kaha Tum Chale Gaye? 💖", play_song_2).pack(pady=5)

footer = tk.Label(
    root,
    text="Made with ❤️ from Germany",
    font=("Helvetica", 9),
    bg="#ffe6f0"
)
footer.pack(side="bottom", pady=10)

# -----------------------------
# SHOW INITIAL MESSAGE
# -----------------------------
root.after(500, lambda: type_text("माऊ, मला तुझी खूप आठवण येत आहे , तुला? मग खालील पैकी कोणतेही बटण choose कर  ❤️"))

root.mainloop()