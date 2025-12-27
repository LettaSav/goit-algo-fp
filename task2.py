import turtle
import math

# Ask user for recursion depth
try:
    order = int(input("Please specify the order: "))
except ValueError:
    print("Please enter a valid integer.")
    exit()

def draw_branch(t, length, depth):
    if depth == 0:
        return

    # Color by depth (optional)
    if depth < 3:
        t.color("brown")
    else:
        t.color("green")
    t.pensize(max(1, depth // 2))

    # Draw current branch
    t.forward(length)

    # Save position and heading
    pos = t.position()
    angle = t.heading()

    # Left branch
    t.left(45)
    draw_branch(t, length * math.sqrt(2) / 2, depth - 1)

    # Restore
    t.penup()
    t.goto(pos)
    t.setheading(angle)
    t.pendown()

    # Right branch
    t.right(45)
    draw_branch(t, length * math.sqrt(2) / 2, depth - 1)

    # Restore (optional, for consistency)
    t.penup()
    t.goto(pos)
    t.setheading(angle)
    t.pendown()

def main():
    screen = turtle.Screen()
    screen.setup(800, 600)
    screen.bgcolor("white")
    screen.title("Pythagoras Tree")

    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.goto(0, -250)
    t.setheading(90)  # Point upward
    t.pendown()

    draw_branch(t, 100, order)

    screen.exitonclick()

if __name__ == "__main__":
    main()
