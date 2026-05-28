
import turtle
import turtle as t
import pandas

screen = t.Screen()
screen.title("US states GAME")
image = "blank_states_img.gif"
screen.addshape(image)
eruzy = t.Turtle()
eruzy.shape(image)
data_file = pandas.read_csv("50_states.csv")

total_states = len(data_file.state)


new_states = []
for states in data_file.state:
    new_states.append(states)

correct_states = []

# ohio = data_file[data_file.state == "Ohio"]
# ohio_turtle = t.Turtle()
# new_x = ohio.x.item()
# new_y = ohio.y.item()
# ohio_turtle.goto(new_x, new_y)
# ohio_turtle.goto(ohio.x, ohio.y)


while len(correct_states) < 50:
    correct_total_states = len(correct_states)
    user_guess = screen.textinput(title=f" {correct_total_states}/{total_states} States Correct", prompt="What is your guess?").title()
    if user_guess == "Exit":
        break
    for stated in new_states:
        if (user_guess == stated):
            new_states.remove(stated)
            correct_states.append(stated)
            stated = data_file[data_file.state == stated]
            new_x = stated.x.item()
            new_y = stated.y.item()
            new_turtle = turtle.Turtle()
            new_turtle.hideturtle()
            new_turtle.penup()
            new_turtle.goto(new_x, new_y)
            new_turtle.write(user_guess, align="left", font=("Arial", 6, "bold"))

new_dict = {
    "missed_states" : new_states
}
new_dict_df = pandas.DataFrame(new_dict)
new_dict_df.to_csv("Missed_State.csv")






