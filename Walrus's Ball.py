# CODE TO COPY
import turtle as trtl
x = trtl
# walrus's body
x.fillcolor("blue")
x.begin_fill()
x.pencolor("blue")
x.left(90)
x.forward(150)
x.right(135)
x.forward(210)
x.right(135)
x.forward(148)
x.end_fill()
# walrus's head
x.penup()
x.right(90)
x.forward(148)
x.pendown()
x.fillcolor("blue")
x.pencolor("blue")
x.begin_fill()
x.left(120)
x.forward(65)
x.left(132)
x.forward(64)
x.end_fill()
# moving head to flippers 
x.penup()
x.right(75)
x.forward(93)
x.pendown()
# walrus's flippers
x.pensize(10)
x.right(25)
x.forward(45)
x.right(180)
x.forward(45)
x.right(225)
x.forward(45)
x.right(180)
x.forward(45)
x.right(18)
x.forward(100)
# walrus's tail
x.pensize(10)
x.forward(100)
x.right(180)
x.forward(60)
x.right(125)
x.forward(50)
# moving for tail to nose
x.penup()
x.right(225)
x.forward(150)
x.right(90)
x.forward(115)
x.left(90)
x.forward(60)
x.pendown()
x.pencolor("black")
x.circle(4)
x.penup()
# nose to eyes
x.right(180)
x.forward(40)
x.left(90)
x.pendown()
# walrus's eye
x.circle(1)
# walrus's eyes to ball

# walrus's ball moving up and down 2-3 times
x.penup()
x.forward(40)
x.left(90)
x.forward(40)
x.pendown()
x.color("Red")
x.turtlesize(4)
x.shape("circle")
x.penup()
x.right(90)

running = True
while running:
  x.forward(20)
  x.forward(20)
  x.forward(20)
  x.backward(60)
  x.speed(1.5)
  duration = 1000000000000
  end_time = x.speed() + duration

wn = trtl.Screen()
wn.mainloop()
