import tkinter as tk

session_count = 0
timer_running = False
timer_id = None  # Store after() id for cancel

def countdown(seconds):
    global timer_running, timer_id
    if seconds >= 0 and timer_running:
        mins, secs = divmod(seconds, 60)
        timer_label.config(text=f"{mins:02d}:{secs:02d}")
        timer_id = window.after(1000, countdown, seconds - 1)
    elif timer_running:
        # Session ended!
        advance_session()
        timer_running = False

def start_timer():
    global session_count, timer_running, timer_id
    if not timer_running:
        timer_running = True
        session_type = ""
        duration = 0
        if session_count % 8 == 7:
            duration = 15 * 60
            session_type = "Long Break"
            status_label.config(text="Long Break", fg="blue")
        elif session_count % 2 == 0:
            duration = 25 * 60
            session_type = "Work"
            status_label.config(text="Work", fg="green")
        else:
            duration = 5 * 60
            session_type = "Short Break"
            status_label.config(text="Break", fg="orange")

        session_counter.config(text=f"Session: {session_count + 1}")
        countdown(duration)

def advance_session():
    global session_count, timer_running
    session_count += 1
    # Sound (Windows only; can comment out)
    try:
        import winsound
        winsound.Beep(440, 350)
    except Exception:
        pass
    if session_count >= 8:
        session_count = 0
        status_label.config(text="All Done! Press Start for new cycle.", fg="purple")
        timer_label.config(text="00:00")
        session_counter.config(text=f"Session: {session_count}")
    else:
        start_timer()

def reset_timer():
    global session_count, timer_running, timer_id
    if timer_id:
        window.after_cancel(timer_id)
        timer_id = None
    session_count = 0
    timer_running = False
    timer_label.config(text="25:00")
    status_label.config(text="Ready", fg="black")
    session_counter.config(text="Session: 0")

def stop_timer():
    global timer_running, timer_id
    timer_running = False
    if timer_id:
        window.after_cancel(timer_id)
        timer_id = None
    status_label.config(text="Stopped", fg="red")

window = tk.Tk()
window.title("Pomodoro Timer")
window.geometry("320x370")
window.configure(bg="#e6f7ff")

timer_label = tk.Label(window, text="25:00", font=("Arial", 40), bg="#e6f7ff")
timer_label.pack(pady=20)

status_label = tk.Label(window, text="Ready", font=("Arial", 20), bg="#e6f7ff")
status_label.pack()

session_counter = tk.Label(window, text="Session: 0", font=("Arial", 15), bg="#e6f7ff")
session_counter.pack(pady=5)

button_frame = tk.Frame(window, bg="#e6f7ff")
button_frame.pack(pady=30)

start_button = tk.Button(button_frame, text="Start", command=start_timer, font=("Arial", 16), bg="#b2f7ef", width=7)
start_button.pack(side="left", padx=10)

stop_button = tk.Button(button_frame, text="Stop", command=stop_timer, font=("Arial", 16), bg="#fed6e3", width=7)
stop_button.pack(side="left", padx=10)

reset_button = tk.Button(button_frame, text="Reset", command=reset_timer, font=("Arial", 16), bg="#f7d6e0", width=7)
reset_button.pack(side="left", padx=10)

window.mainloop()