# ⏳ Pomodoro Timer (Tkinter Edition)

A beautifully simple and robust Pomodoro Timer app built with Python and Tkinter! Boost productivity by timing your focused work sessions and breaks, and keep your day on track with clear session labels and easy controls.

---

## ✨ Features

- **25/5 Pomodoro cycles:** 25-minute work, 5-minute short break, 15-minute long break every 4 cycles
- **Start, Stop, Reset buttons:** All do exactly what you'd expect (reset is now fully reliable!)
- **Visual session tracker:** See current session number
- **Current session status/label** (work, break, long break, all done, stopped)
- **Color feedback** for session status
- **Optional sound alert** at each transition (works on Windows)
- **Responsive, beginner-friendly GUI**

---

## 🚀 How to Run

1. **Install Python 3**
2. No extra dependencies required (uses only Tkinter, which comes with Python)
3. **Save as `pomodoro.py`**
4. **Run the script in terminal:**
    ```
    python pomodoro.py
    ```

---

## 🧑‍💻 Usage

- **Start:** Click “Start” to begin a Pomodoro or break.
- **Stop:** Click “Stop” to pause. Click “Start” to resume the current session.
- **Reset:** Click “Reset” any time to restore timer and session count (resets everything).
- **Session Counter:** See how many cycles you’ve completed.
- **Status & Color:** Easily spot what part of the cycle you’re in.

---

## 🗂️ How It Works

- Uses `window.after` for accurate timing and safe cancellations
- Keeps track of session count, type, and gives guidance/status for user
- Fully resets label, timer, and color cues with each state
- Optional beep at each session transition (comment out or modify for non-Windows systems)

---

## 📄 License

MIT License — free for learning, teaching, and tinkering.

---

A perfect small project for those learning Python GUIs—or needing a reliable Pomodoro partner!
