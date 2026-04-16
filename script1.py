import tkinter as tk
from tkinter import colorchooser

current_color = 'black'
brush_size = 5
drawing = False
last_x = None
last_y = None
eraser_mode = False
pipetka_mode = False


def start_draw(event):
    global drawing, last_x, last_y
    drawing = True
    last_x, last_y = event.x, event.y


def draw(event):
    global last_x, last_y, drawing

    if drawing:
        x, y = event.x, event.y

        if eraser_mode:
            draw_color = 'white'
        else:
            draw_color = current_color
        canvas.create_line(last_x, last_y, x, y,width=brush_size,fill=draw_color,capstyle=tk.ROUND,smooth=True)
        last_x, last_y = x, y


def stop_draw(event):
    global drawing
    drawing = False


def change_color():
    global current_color
    color = colorchooser.askcolor(title="ПАЛИТРА")
    if color[1]:
        current_color = color[1]
        color_indicator.config(bg=current_color)


def change_brush_size(val):
    global brush_size
    brush_size = int(val)
    size_label.config(text=f"Размер: {brush_size}",fg='#FFFAFA',)


def toggle_eraser():
    global eraser_mode
    eraser_mode = not eraser_mode

    if eraser_mode:
        eraser_btn.config(relief=tk.SUNKEN,text="КИСТЬ",fg='#FFFAFA', bg='#2D2D2D')
        status_label.config(text="Режим: ЛАСТИК", fg='#FFFAFA')
    else:
        eraser_btn.config(relief=tk.RAISED,text="ЛАСТИК",fg='#FFFAFA', bg='#2D2D2D')
        status_label.config(text="Режим: КИСТЬ", fg='#FFFAFA')


def clear_canvas():
    canvas.delete("all")
    canvas.create_rectangle(0, 0, canvas.winfo_width(), canvas.winfo_height(), fill='white', outline='white')


root = tk.Tk()
root.title("Paint67333")
root.geometry("900x650")
root.configure(bg='#1E1E1E')


#кнопки
top_panel = tk.Frame(root, bg='#2D2D2D', height=50)
top_panel.pack(fill=tk.X, padx=5, pady=5)


color_btn = tk.Button(top_panel, text="Выбрать цвет",bg='#2D2D2D',fg='#FFFAFA', command=change_color, width=12)
color_btn.pack(side=tk.LEFT, padx=5)


color_indicator = tk.Label(top_panel, text="  ", bg=current_color,width=5, height=1, relief=tk.SUNKEN)
color_indicator.pack(side=tk.LEFT, padx=5)

eraser_btn = tk.Button(top_panel, text="ЛАСТИК",bg='#2D2D2D',fg='#FFFAFA', command=toggle_eraser, width=12)
eraser_btn.pack(side=tk.LEFT, padx=5)

clear_btn = tk.Button(top_panel, text="Очистить всё", command=clear_canvas,bg='#e32636', width=12)
clear_btn.pack(side=tk.LEFT, padx=5)

size_frame = tk.Frame(root, bg='#2D2D2D')
size_frame.pack(fill=tk.X, padx=5, pady=2)

tk.Label(size_frame, text="Толщина кисти:",fg='#FFFAFA', bg='#2D2D2D').pack(side=tk.LEFT, padx=5)

size_slider = tk.Scale(size_frame, from_=1, to=30,bg='#2D2D2D',troughcolor='#2D2D2D',activebackground='#e32636',highlightbackground='#1E1E1E', orient=tk.HORIZONTAL,command=change_brush_size, length=200)
size_slider.set(brush_size)
size_slider.pack(side=tk.LEFT, padx=5)
size_label = tk.Label(size_frame, text=f"Размер: {brush_size}",fg='#FFFAFA', bg='#2D2D2D', width=10)
size_label.pack(side=tk.LEFT, padx=5)

status_label = tk.Label(root, text="Режим: КИСТЬ",fg='#FFFAFA', bg='#2D2D2D',relief=tk.SUNKEN, anchor=tk.W)
status_label.pack(fill=tk.X, padx=5, pady=2)

canvas = tk.Canvas(root, bg='white', width=800, height=550)
canvas.pack(padx=5, pady=5, expand=True, fill=tk.BOTH)

canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", stop_draw)


root.mainloop()