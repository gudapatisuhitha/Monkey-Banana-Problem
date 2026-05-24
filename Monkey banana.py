# Monkey Banana Problem in Python

class MonkeyBanana:
    def __init__(self):
        self.monkey_position = "door"
        self.box_position = "window"
        self.banana_position = "center"
        self.on_box = False
        self.has_banana = False

    def move_monkey(self, position):
        self.monkey_position = position
        print(f"Monkey moved to {position}")

    def push_box(self, position):
        if self.monkey_position == self.box_position:
            self.box_position = position
            self.monkey_position = position
            print(f"Monkey pushed the box to {position}")
        else:
            print("Monkey is not near the box")

    def climb_box(self):
        if self.monkey_position == self.box_position:
            self.on_box = True
            print("Monkey climbed onto the box")
        else:
            print("Box is not near the monkey")

    def grab_banana(self):
        if self.on_box and self.box_position == self.banana_position:
            self.has_banana = True
            print("Monkey grabbed the banana!")
        else:
            print("Monkey cannot reach the banana")

# Create object
problem = MonkeyBanana()

# Steps to solve the problem
problem.move_monkey("window")
problem.push_box("center")
problem.climb_box()
problem.grab_banana()

# Final result
if problem.has_banana:
    print("Goal Achieved: Monkey has the banana")
else:
    print("Goal Not Achieved")
