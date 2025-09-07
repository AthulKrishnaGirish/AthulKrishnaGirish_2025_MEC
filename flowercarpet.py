import tkinter as tk
import math

def draw_circle(canvas, x, y, r, color, outline=""):
    canvas.create_oval(x-r, y-r, x+r, y+r, fill=color, outline=outline)

def draw_rectangle(canvas, x, y, w, h, angle, fill, outline=""):
    pts = []
    for dx, dy in [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]:
        rx = dx*math.cos(angle) - dy*math.sin(angle)
        ry = dx*math.sin(angle) + dy*math.cos(angle)
        pts.append((x+rx, y+ry))
    canvas.create_polygon(pts, fill=fill, outline=outline)

def draw_square(canvas, x, y, side, angle, color):
    pts = []
    for dx, dy in [(-side/2,-side/2),(side/2,-side/2),(side/2,side/2),(-side/2,side/2)]:
        rx = dx*math.cos(angle) - dy*math.sin(angle)
        ry = dx*math.sin(angle) + dy*math.cos(angle)
        pts.append((x+rx, y+ry))
    canvas.create_polygon(pts, fill=color, outline=color)

def draw_ellipse(canvas, x, y, w, h, angle, fill, outline, stroke_width=1):
    steps = 60
    pts = []
    for i in range(steps):
        t = 2*math.pi*i/steps
        dx = (w/2)*math.cos(t)
        dy = (h/2)*math.sin(t)
        rx = dx*math.cos(angle) - dy*math.sin(angle)
        ry = dx*math.sin(angle) + dy*math.cos(angle)
        pts.append((x+rx, y+ry))
    canvas.create_polygon(pts, fill=fill, outline=outline, width=stroke_width)

def repeat(canvas, func, n, rotate_step):
    for i in range(n):
        func(i*rotate_step)

# MAIN DESIGN
def pookkalam(canvas, cx, cy):
    # outermost rings
    draw_circle(canvas,cx,cy,300,"#034707")
    draw_circle(canvas,cx,cy,295,"#19691E")
    draw_circle(canvas,cx,cy,290,"#38893F")
    draw_circle(canvas,cx,cy,285,"#9ED83B")
    draw_circle(canvas,cx,cy,280,"#E4E782")
    draw_circle(canvas,cx,cy,278,"#EAEEE3")
    draw_circle(canvas,cx,cy,275,"#5c0d13")

    # concentric rotated rectangles
    def ring_rect(w,h,fill,outline,rot0):
        repeat(canvas, lambda ang: draw_rectangle(canvas,cx,cy,w,h,math.radians(ang+rot0),fill,outline),
               15,360/15)

    ring_rect(380,380,"maroon","maroon",0)
    ring_rect(360,360,"brown","brown",15)
    ring_rect(340,340,"red","red",0)
    ring_rect(320,320,"orange","orange",15)
    ring_rect(300,300,"yellow","yellow",0)
    ring_rect(280,280,"white","white",15)

    # inner green circles
    for r,col in [(200,"black"),(190,"#045504"),(180,"#057405"),
                  (170,"#0c910c"),(160,"#53e453")]:
        draw_circle(canvas,cx,cy,r,col,"")

    # INNER DESIGN
    # outer rotated squares
    for i in range(10):
        draw_square(canvas, cx, cy, 225, math.radians(i*30+15), "#f4ff59")
    for i in range(10):
        draw_square(canvas, cx, cy, 185, math.radians(i*30), "orange")
    for i in range(10):
        draw_square(canvas, cx, cy, 150, math.radians(i*30+15), "#ba1b09")
    for i in range(10):
        draw_square(canvas, cx, cy, 125, math.radians(i*30), "#7d1004")

    # central circles
    draw_circle(canvas, cx, cy, 50, "yellow")
    draw_circle(canvas, cx, cy, 45, "green")
    draw_circle(canvas, cx, cy, 40, "white")

    # inner petal ring
    for i in range(30):
        angle = math.radians(i*12) 
        dx = 17*math.cos(angle)
        dy = 17*math.sin(angle)
        draw_ellipse(canvas, cx+dx, cy+dy, 7,  53, angle+math.radians(25),
                     fill="red", outline="red", stroke_width=3)
        
       
    # inner small circles
    draw_circle(canvas, cx, cy, 25, "#f4ff59", "#f4ff59")
    draw_circle(canvas, cx, cy, 18, "orange", "orange")
    draw_circle(canvas, cx, cy, 12, "#ba1b09", "#ba1b09")
    draw_circle(canvas, cx, cy, 7, "#7d1004", "#7d1004")


root = tk.Tk()
root.title("Code-A-Pookkalam🌸Athul Krishna Girish")
W,H = 900,900
canvas = tk.Canvas(root, width=W, height=H, bg="white")
canvas.pack()
pookkalam(canvas,W//2,H//2)
root.mainloop()
