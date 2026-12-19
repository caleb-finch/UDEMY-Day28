from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    window.after_cancel(timer)
    label_timer.config(text="Timer")
    canvas.itemconfig(timer_text, text="00:00")
    label_checkmark.config(text="")
    global reps
    reps = 0


# ---------------------------- TIMER MECHANISM ------------------------------- # 

def start_timer():
    global reps
    checkmark_string = ""
    reps += 1
    # work_sec =  WORK_MIN * 60
    # short_break_sec = SHORT_BREAK_MIN * 60
    # long_break_sec = LONG_BREAK_MIN * 60
    work_sec =  5
    short_break_sec = 3
    long_break_sec = 10
    if reps == 8:
        print("long break")
        label_timer.config(text="Long Break",fg=RED)
        count_down(long_break_sec)
        reps = 0
    elif reps % 2 == 0:
        print("short break")
        label_timer.config(text="Short Break",fg=PINK)
        count_down(short_break_sec)
    else:
        print("WORK")
        label_timer.config(text="DON'T STOP WORKING",fg=GREEN)
        count_down(work_sec)



# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    count_min = math.floor(count/60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count-1)
    else:
        start_timer()
        marks = ""
        work_sessions = math.floor(reps/2)
        for _ in range(work_sessions):
            marks += "✔"
        label_checkmark.config(text=marks)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Tomato")
window.config(padx=100, pady=50, bg=YELLOW)

##Canvas
canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100 , 112, image=tomato_img)
timer_text = canvas.create_text(100,130, text="00:00", fill="white",font=(FONT_NAME,35,"bold"))
canvas.grid(column=1,row=1)


##LABELS
label_timer = Label(text="Timer",fg=GREEN, bg=YELLOW, font=(FONT_NAME,35,"bold"))
label_timer.grid(column=1,row=0)
#✔
label_checkmark = Label(fg=GREEN, bg=YELLOW, font=(FONT_NAME,15))
label_checkmark.grid(column=1,row=3)

##BUTTONS
button_start = Button(text="Start", relief="raised", command=start_timer)
button_start.grid(column=0,row=2)

button_reset = Button(text="Reset", relief="raised", command=reset_timer)
button_reset.grid(column=2,row=2)



window.mainloop()