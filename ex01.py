from tkinter import *
import random
from token import NAME

game_width = 1000 
game_height = 700
speed= 100
space_size = 50
parts_body = 3
snake_color = "yellow"
food_color = "red"
background_color = "green"

class Snake:
    
    def __init__(self):
        self.body_size = parts_body
        self.coordinates = []
        self.squares = []

        for i in range(0, parts_body):
            self.coordinates.append([0, 0])
        
        for x, y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + space_size, y + space_size, fill=snake_color, tag="snake")
            self.squares.append(square)

class Food:
    
    def __init__(self):
        x = random.randint(0, (game_width // space_size) - 1) * space_size
        y = random.randint(0, (game_height // space_size) - 1) * space_size

        self.coordinates = [x,y]

        canvas.create_oval(x, y, x + space_size, y + space_size, fill=food_color, tag="food")

def next_turn(snake, food):
    global direction
    
    x, y = snake.coordinates[0]
    if direction == "Up":
        y -= space_size
    elif direction == "Down":
        y += space_size
    elif direction == "Left":
        x -= space_size
    elif direction == "Right":
        x += space_size

    snake.coordinates.insert(0, (x, y))

    square = canvas.create_rectangle(x, y, x + space_size, y + space_size, fill=snake_color, tag="snake")
    snake.squares.insert(0, square)

    if x == food.coordinates[0] and y == food.coordinates[1]:
        global SCORE
        SCORE += 1

        label.config(text="Score:{}".format(SCORE))
        canvas.delete("food")

        food = Food()
    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    if check_collisions(snake):
        game_over()
    else:    
        window.after(speed, next_turn, snake, food)

def change_directions(new_direction):
    global direction
    
    if new_direction == "Left" and direction != "Right":
        direction = new_direction
    elif new_direction == "Right" and direction != "Left":
        direction = new_direction
    elif new_direction == "Up" and direction != "Down":
        direction = new_direction
    elif new_direction == "Down" and direction != "Up":
        direction = new_direction

def check_collisions(snake):
    x, y = snake.coordinates[0]

    if x < 0 or x >= game_width:
        return True
    
    elif y < 0 or y >= game_height:
        return True
    
    for part_body in snake.coordinates[1:]:
        if x == part_body[0] and y == part_body[1]:
            print("game over")
            return True
def game_over():
    canvas.delete(all)
    canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2,
                    font=("Arial" , 70) , text="GAME OVER", fill="red", tag="gameover")


window = Tk()
window.title("Snake Game")
window.resizable(False, False)

SCORE = 0
direction = "Down"   # <<<<<<<<<< agora está certo!

label = Label(window, text="Score:{}".format(SCORE), font=("Arial", 40)) 
label.pack()

canvas = Canvas(window, bg=background_color, width=game_width, height=game_height)
canvas.pack()

window.update() 

window_width = window.winfo_width()
window_height= window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
 
X = int((screen_width/5) - (window_width/5))
Y = int((screen_height/5) - (window_height/5))

window.geometry(f"{window_width}x{window_height}+{X}+{Y}")

# binds corrigidos
window.bind("<Left>", lambda event: change_directions("Left"))
window.bind("<Right>", lambda event: change_directions("Right")) # corrigido
window.bind("<Up>", lambda event: change_directions("Up"))
window.bind("<Down>", lambda event: change_directions("Down"))

snake = Snake()
food = Food()

next_turn(snake, food)

window.mainloop()




print("fim do programa")