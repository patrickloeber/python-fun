import tkinter as tk
import time

def start():
    global started_at
    if started_at is not None:
        return
    started_at = time.monotonic()
    start_button['state'] = 'disabled'
    stop_button['state'] = 'active'
    update()

def stop():
    global started_at, elapsed_time, timer_id
    if started_at is None:
        return
    elapsed_time += time.monotonic() - started_at
    started_at = None
    time_label.after_cancel(timer_id)
    timer_id = None
    display(elapsed_time)
    start_button['state'] = 'active'
    stop_button['state'] = 'disabled'

def reset():
    global elapsed_time
    stop()
    elapsed_time = 0
    display(0)

def display(total):
    hours, remainder = divmod(int(total), 3600)
    minutes, seconds = divmod(remainder, 60)
    time_label.config(text=f"{hours:02d}:{minutes:02d}:{seconds:02d}")

def update():
    global timer_id
    total = elapsed_time + (time.monotonic() - started_at)
    display(total)
    # Schedule the next whole second, even after a pause or delayed callback.
    delay = 1000 - int((total % 1) * 1000)
    timer_id = time_label.after(delay, update)

started_at = None
timer_id = None
elapsed_time = 0

root = tk.Tk()
root.title("Cool Stopwatch")

time_label = tk.Label(root, text="00:00:00", font=('Helvetica', 48))
time_label.pack(padx=20, pady=20)

start_button = tk.Button(root, text="Start", font=('Helvetica', 16), command=start)
start_button.pack(side="left", padx=10)
stop_button = tk.Button(root, text="Stop", font=('Helvetica', 16), command=stop)
stop_button.pack(side="left", padx=10)
reset_button = tk.Button(root, text="Reset", font=('Helvetica', 16), command=reset)
reset_button.pack(side="left", padx=10)

stop_button['state'] = 'disabled'

root.mainloop()
