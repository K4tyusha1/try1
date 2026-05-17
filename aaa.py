from tkinter import *
import math

root = Tk()
root.title("deneme")
root.resizable(width=False, height=False)
root.geometry("300x300")


projectiles = []
fire_cooldown = 0
proj_speed = 8

width = 900
height = 600
p_speed = 6
npc_speed = 1
tps = 125
tickrate = 8
player_x = 450
player_y = 250
npc_x = 700
npc_y = 240
keys={}

wx1 = 300
wy1 = 100
wx2 = 600
wy2 = 130
w2x1 = 300
w2y1 = 400
w2x2 = 600
w2y2 = 430

top = None
canvas = None


def fire_projectile():
    global fire_cooldown

    if fire_cooldown > 0:
        fire_cooldown -= 1
        return

    sx = npc_x + 15
    sy = npc_y + 15

    tx = player_x + 15
    ty = player_y + 15

    px = tx - sx
    py = ty - sy

    distance = math.sqrt(math.pow(px, 2) + math.pow(py, 2))

    if distance == 0: return


    yon_x = px / distance
    yon_y = py / distance


    vx = yon_x * proj_speed
    vy = yon_y * proj_speed


    projectiles.append({"x": sx, "y": sy, "vx": vx, "vy": vy})

    fire_cooldown = 75


def settings():
    global entry_p_hiz,entry_npc_hiz,p_speed,npc_speed,tps,tickrate,top,canvas

    try:
        p_speed = int(entry_p_hiz.get())
        npc_speed = int(entry_npc_hiz.get())
        tps = int(entry_tps.get())
        tickrate = 1000 // tps
    except ValueError:
        pass

    root.withdraw()

    top = Toplevel(root)
    top.title("deneme")
    canvas = Canvas(top, width=width, height=height, bg="black")
    canvas.pack()

    top.focus_force()
    top.grab_set()

    top.bind("<KeyPress>", key_down)
    top.bind("<KeyRelease>", key_up)

    draw()


def bg_maker():
    for j in range(height // 50):
        for i in range(width // 50):
            x1 = i * 50
            y1 = j * 50
            x2 = x1 + 50
            y2 = y1 + 50

            if (i + j) % 2 == 0:
                renk = "white"
            else:
                renk = "gray40"

            canvas.create_rectangle(x1, y1, x2, y2, fill=renk, outline="")


def key_down(event):
    keys[event.keysym] = True

def key_up(event):
    keys[event.keysym] = False

def wall_maker():
    canvas.create_rectangle(wx1, wy1, wx2, wy2, fill="green")
    canvas.create_rectangle(w2x1, w2y1, w2x2, w2y2, fill="black")


def action_box_mech():
    global player_x,player_y
    if player_x < 0:
        player_x = 0
    if player_y < 0:
        player_y = 0
    if player_x > width-30:
        player_x = width - 30
    if player_y > height-30:
        player_y = height - 30

    p_sol = player_x
    p_sag = player_x + 30
    p_ust = player_y
    p_alt = player_y + 30


    if (p_sag > wx1 and p_sol < wx2 and p_alt > wy1 and p_ust < wy2):

        if keys.get("D") or keys.get("d"): player_x -= p_speed-1
        if keys.get("A") or keys.get("a"): player_x += p_speed-1
        if keys.get("W") or keys.get("w"): player_y += p_speed-1
        if keys.get("S") or keys.get("s"): player_y -= p_speed-1

    if (p_sag > w2x1 and p_sol < w2x2 and p_alt > w2y1 and p_ust < w2y2):
        if keys.get("D") or keys.get("d"): player_x -= p_speed
        if keys.get("A") or keys.get("a"): player_x += p_speed
        if keys.get("W") or keys.get("w"): player_y += p_speed
        if keys.get("S") or keys.get("s"): player_y -= p_speed

def npc_move():
    global npc_x,npc_y
    if player_x < npc_x: npc_x -= npc_speed
    if player_y < npc_y: npc_y -= npc_speed
    if player_x > npc_x: npc_x += npc_speed
    if player_y > npc_y: npc_y += npc_speed

def update():
    global player_x,player_y
    if keys.get("D") or keys.get("d"): player_x += p_speed
    if keys.get("A") or keys.get("a"): player_x -= p_speed
    if keys.get("W") or keys.get("w"): player_y -= p_speed
    if keys.get("S") or keys.get("s"): player_y += p_speed

    action_box_mech()
    npc_move()

    fire_projectile()

    for p in projectiles[:]:
        p["x"] += p["vx"]
        p["y"] += p["vy"]

        if p["x"] < 0 or p["x"] > width or p["y"] < 0 or p["y"] > height:
            projectiles.remove(p)

def draw():
    canvas.delete("all")
    bg_maker()
    wall_maker()
    canvas.create_rectangle(player_x,player_y,player_x+30,player_y+30,fill="red")
    canvas.create_rectangle(npc_x, npc_y, npc_x + 30, npc_y + 30, fill="yellow")

    fire_projectile()

    for p in projectiles[:]:
        p["x"] += p["vx"]
        p["y"] += p["vy"]

    for p in projectiles[:]:
        canvas.create_line(p["x"], p["y"], p["x"] + (p["vx"] * 5), p["y"] + (p["vy"] * 5), fill="cyan", width=9)

    update()
    top.after(tickrate,draw)

Label(root,text="istediğiniz oyuncunun hızını giriniz").pack()
entry_p_hiz = Entry(root)
entry_p_hiz.pack()
Label(root,text="istediğiniz npcnin hızını giriniz").pack()
entry_npc_hiz = Entry(root)
entry_npc_hiz.pack()
Label(root,text="istediğiniz tick hızını giriniz").pack()
entry_tps = Entry(root)
entry_tps.pack()
Label(root,text="varsayılan değerleri kullanmak için girdileri boş bırakınız.").pack()
buton = Button(root, text="Onayla", command=settings)
buton.pack()


root.mainloop()
