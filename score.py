from turtle import Turtle
ALIGNMENT = "center"
FONT =("TimesNewRoman", 20, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        with open("data.txt") as num:
            self.highscore = int(num.read())
        self.color("white")
        self.goto(0, 260)
        self.score = 0
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(arg=f"Score: {self.score} Highscore: {self.highscore}", align=ALIGNMENT, font=FONT)

    def reset(self):
        if self.score > self.highscore and self.score > 0:
            self.highscore = self.score
            with open("data.txt", mode="w") as num:
                num.write(str(self.highscore))
        self.score = 0
        self.update_score()

    def increase_score(self):
        self.score += 1
        self.update_score()
