from turtle import Turtle

STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20

class Snake:
    def __init__(self):

        self.segments = []
        #it already calls create_snake, so I don't need to call it manually in main
        self.crate_snake()
        self.head = self.segments[0]

    def crate_snake(self):
        for position in STARTING_POSITIONS:
            self.add_segment(position)


    def snake_move(self):

            for seg_num in range(len(self.segments) - 1, 0, -1):
                new_x = self.segments[seg_num - 1].xcor()
                new_y = self.segments[seg_num - 1].ycor()
                self.segments[seg_num].goto(new_x, new_y)

            self.segments[0].forward(MOVE_DISTANCE)

    def extend(self):
        self.add_segment(self.segments[-1].position())

    def add_segment(self, position):
        new_segment = Turtle("square")
        new_segment.penup()
        new_segment.color("white")
        new_segment.goto(position)
        self.segments.append(new_segment)

    def reset(self):
        for seg in self.segments:
            seg.goto(1000, 1000)
        self.segments.clear()
        self.crate_snake()
        self.head = self.segments[0]

    #it's not the cleanest but it works and I won't copy the one in the video
    def up(self):
        if self.head.heading() == 0:
            self.head.left(90)
        elif self.head.heading() == 180:
            self.head.right(90)

    def left(self):
        if self.head.heading() == 90:
            self.head.left(90)
        elif self.head.heading() == 270:
            self.head.right(90)

    def right(self):
        if self.head.heading() == 90:
            self.head.right(90)
        elif self.head.heading() == 270:
            self.head.left(90)

    def down(self):
        if self.head.heading() == 180:
            self.head.left(90)
        elif self.head.heading() == 0:
            self.head.right(90)
