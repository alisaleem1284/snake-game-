import tkinter
import random

ROWS = 20
COLS = 20
TILE_SIZE = 20
WINDOW_WITHD = TILE_SIZE * ROWS
WINDOW_HIGHT = TILE_SIZE * COLS

class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y

# class Tile:
#     def ___int___(self, x, y):
#         self.x = x
#         self.y = y
# game windown

window  = tkinter.Tk()
window.title("snake game")
window.resizable(False,False)
canvas = tkinter.Canvas(window, bg = "black", width = WINDOW_WITHD , height =  WINDOW_HIGHT, borderwidth=  0, highlightthickness= 0)
canvas.pack()
window.update()

# center the window


window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2)-(window_height/2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

# initialize game
snake = Tile (5*TILE_SIZE, 5*TILE_SIZE)
food = Tile(10*TILE_SIZE, 10*TILE_SIZE)
snake_body = []
velocityx = 0
velocityy = 0
game_over = False
score = 0


def change_diretion(e):
    # print(e)
    # print(e.keysym)
    global velocityx,velocityy, game_over
    if (game_over):
        return

    if e.keysym == "Up" and velocityy != 1:
        velocityx = 0
        velocityy = -1
    elif e.keysym == "Down" and velocityy != -1:
        velocityx = 0
        velocityy = 1
    elif e.keysym == "Left" and velocityx != 1:
        velocityx = -1
        velocityy = 0
    elif e.keysym == "Right" and velocityx != -1:
        velocityx = 1
        velocityy = 0
    

def move():
    global snake , food, snake_body, game_over, score
    if (game_over):
        return
    

    if (snake.x < 0 or snake.x >= window_width or snake.y <= 0 or snake.y >= WINDOW_HIGHT):
        game_over = True
        return
    

    for tile in snake_body:
        if (snake.x == tile.x and snake.y == tile.y ):
            game_over = True
            return
        # collision

    if (snake.x == food.x and snake.y == food.y):
        snake_body.append(Tile(food.x, food.y))
        food.x = random.randint(0,COLS-1) * TILE_SIZE
        food.y = random.randint(0,ROWS-1) * TILE_SIZE
        score += 1

    for i in range(len(snake_body) -1,-1,-1):
        tile = snake_body[i]
        if  (i == 0):
            tile.x = snake.x
            tile.y = snake.y

        else:
            prve_tile = snake_body[i -1]
            tile.x = prve_tile.x
            tile.y = prve_tile.y


    snake.x += velocityx * TILE_SIZE
    snake.y += velocityy * TILE_SIZE



def draw():
    global snake , food,snake_body,game_over,score
    move()
    canvas.delete("all")
        # drwa food
    canvas.create_rectangle(food.x, food.y,food.x + TILE_SIZE, food.y + TILE_SIZE, fill="red")

    # adrwa snake
    canvas.create_rectangle(snake.x, snake.y,snake.x + TILE_SIZE,snake.y + TILE_SIZE, fill =  "lime green")


    for tile in snake_body:
        canvas.create_rectangle(tile.x,tile.y,tile.x + TILE_SIZE, tile.y + TILE_SIZE, fill= "lime green")

    if (game_over):
        canvas.create_text(window_width/2,WINDOW_WITHD/2, font = "arial 20", text = f"game over:{score}" , fill= "white")
    else:
        canvas.create_text( 30, 20, font= "airal 10", text= f"score:{score}", fill= "white")

    # # drwa food
    # canvas.create_rectangle(food.x, food.y,food.x + TILE_SIZE, food.y + TILE_SIZE, fill="red")


    window.after(100, draw)


draw()


window.bind("<KeyRelease>", change_diretion)
window.mainloop()
