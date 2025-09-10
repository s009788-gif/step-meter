step = 0
start = 0
# Reset when Button A is presseed.

def on_button_pressed_a():
    global step
    step = 0
input.on_button_pressed(Button.A, on_button_pressed_a)

# Pause or resume counting when Button B is presseed.

def on_button_pressed_b():
    global start
    if start == 0:
        start = 1
    else:
        start = 0
input.on_button_pressed(Button.B, on_button_pressed_b)

# The number of steps increments by 1 every time a step is detected

def on_gesture_shake():
    global step
    if start == 1:
        step += 1
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

# Show the number of steps (LEDs)

def on_forever():
    basic.show_number(step)
basic.forever(on_forever)