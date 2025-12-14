import turtle
import random

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("#1a1a2e")  # Dark blue background
screen.title("Colorful Polygons with Turtle")
screen.setup(width=800, height=600)

# Create turtle object
pen = turtle.Turtle()
pen.speed(3)  # Moderate speed to see the drawing
pen.width(3)

# Function to draw equilateral triangle
def draw_equilateral_triangle(x, y, size, fill_color, outline_color):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.fillcolor(fill_color)
    pen.pencolor(outline_color)
    pen.begin_fill()
    for _ in range(3):
        pen.forward(size)
        pen.left(120)
    pen.end_fill()

# Function to draw rectangle
def draw_rectangle(x, y, width, height, fill_color, outline_color):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.fillcolor(fill_color)
    pen.pencolor(outline_color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(width)
        pen.left(90)
        pen.forward(height)
        pen.left(90)
    pen.end_fill()

# Function to draw hexagon
def draw_hexagon(x, y, size, fill_color, outline_color):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.fillcolor(fill_color)
    pen.pencolor(outline_color)
    pen.begin_fill()
    for _ in range(6):
        pen.forward(size)
        pen.left(60)
    pen.end_fill()

# Function to draw square
def draw_square(x, y, size, fill_color, outline_color):
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.fillcolor(fill_color)
    pen.pencolor(outline_color)
    pen.begin_fill()
    for _ in range(4):
        pen.forward(size)
        pen.left(90)
    pen.end_fill()

# Draw title
pen.penup()
pen.goto(0, 250)
pen.pencolor("white")
pen.write("Colorful Polygons Gallery", align="center", font=("Arial", 20, "bold"))

# Draw Equilateral Triangle
print("Drawing Equilateral Triangle...")
draw_equilateral_triangle(-300, 100, 100, "#ff6b6b", "#c92a2a")

# Add label
pen.penup()
pen.goto(-250, 50)
pen.pencolor("#ff6b6b")
pen.write("Triangle", align="center", font=("Arial", 12, "normal"))

# Draw Rectangle
print("Drawing Rectangle...")
draw_rectangle(-100, 100, 120, 80, "#4ecdc4", "#0a7e76")

# Add label
pen.penup()
pen.goto(-40, 50)
pen.pencolor("#4ecdc4")
pen.write("Rectangle", align="center", font=("Arial", 12, "normal"))

# Draw Hexagon
print("Drawing Hexagon...")
draw_hexagon(150, 100, 60, "#ffe66d", "#d4a20a")

# Add label
pen.penup()
pen.goto(210, 50)
pen.pencolor("#ffe66d")
pen.write("Hexagon", align="center", font=("Arial", 12, "normal"))

# Draw a decorative pattern - spiral of squares
print("Drawing decorative spiral pattern...")
pen.penup()
pen.goto(0, -100)
pen.pendown()
pen.pencolor("#a8dadc")
colors = ["#ff006e", "#8338ec", "#3a86ff", "#fb5607", "#ffbe0b"]
for i in range(36):
    pen.fillcolor(colors[i % len(colors)])
    pen.begin_fill()
    for _ in range(4):
        pen.forward(50)
        pen.left(90)
    pen.end_fill()
    pen.right(10)

# Draw random small triangles as decoration
print("Adding decorative elements...")
pen.width(2)
for _ in range(8):
    x = random.randint(-350, 350)
    y = random.randint(-250, -150)
    size = random.randint(20, 40)
    color = random.choice(["#ff006e", "#8338ec", "#3a86ff", "#fb5607", "#ffbe0b", "#06ffa5"])
    draw_equilateral_triangle(x, y, size, color, color)

# Hide turtle and finish
pen.hideturtle()

# Add completion message
pen.penup()
pen.goto(0, -280)
pen.pencolor("white")
pen.write("Click anywhere to close", align="center", font=("Arial", 10, "italic"))

print("\nPolygon drawing complete!")
print("Click on the window to close it.")

# Keep window open until clicked
screen.exitonclick()
{
  "name": "my-v0-project",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "eslint ."
  },
  "dependencies": {
    "@hookform/resolvers": "^3.10.0",
    "@radix-ui/react-accordion": "1.2.2",
    "@radix-ui/react-alert-dialog": "1.1.4",
    "@radix-ui/react-aspect-ratio": "1.1.1",
    "@radix-ui/react-avatar": "1.1.2",
    "@radix-ui/react-checkbox": "1.1.3",
    "@radix-ui/react-collapsible": "1.1.2",
    "@radix-ui/react-context-menu": "2.2.4",
    "@radix-ui/react-dialog": "1.1.4",
    "@radix-ui/react-dropdown-menu": "2.1.4",
    "@radix-ui/react-hover-card": "1.1.4",
    "@radix-ui/react-label": "2.1.1",
    "@radix-ui/react-menubar": "1.1.4",
    "@radix-ui/react-navigation-menu": "1.2.3",
    "@radix-ui/react-popover": "1.1.4",
    "@radix-ui/react-progress": "1.1.1",
    "@radix-ui/react-radio-group": "1.2.2",
    "@radix-ui/react-scroll-area": "1.2.2",
    "@radix-ui/react-select": "2.1.4",
    "@radix-ui/react-separator": "1.1.1",
    "@radix-ui/react-slider": "1.2.2",
    "@radix-ui/react-slot": "1.1.1",
    "@radix-ui/react-switch": "1.1.2",
    "@radix-ui/react-tabs": "1.1.2",
    "@radix-ui/react-toast": "1.2.4",
    "@radix-ui/react-toggle": "1.1.1",
    "@radix-ui/react-toggle-group": "1.1.1",
    "@radix-ui/react-tooltip": "1.1.6",
    "@vercel/analytics": "1.3.1",
    "autoprefixer": "^10.4.20",
    "class-variance-authority": "^0.7.1",
    "clsx": "^2.1.1",
    "cmdk": "1.0.4",
    "date-fns": "4.1.0",
    "embla-carousel-react": "8.5.1",
    "input-otp": "1.4.1",
    "lucide-react": "^0.454.0",
    "next": "16.0.10",
    "next-themes": "^0.4.6",
    "react": "19.2.0",
    "react-day-picker": "9.8.0",
    "react-dom": "19.2.0",
    "react-hook-form": "^7.60.0",
    "react-resizable-panels": "^2.1.7",
    "recharts": "2.15.4",
    "sonner": "^1.7.4",
    "tailwind-merge": "^3.3.1",
    "tailwindcss-animate": "^1.0.7",
    "vaul": "^1.1.2",
    "zod": "3.25.76"
  },
  "devDependencies": {
    "@tailwindcss/postcss": "^4.1.9",
    "@types/node": "^22",
    "@types/react": "^19",
    "@types/react-dom": "^19",
    "postcss": "^8.5",
    "tailwindcss": "^4.1.9",
    "tw-animate-css": "1.3.3",
    "typescript": "^5"
  }
}
