let step = 0
let start = 0
//  Reset when Button A is presseed.
input.onButtonPressed(Button.A, function on_button_pressed_a() {
    
    step = 0
})
//  Pause or resume counting when Button B is presseed.
input.onButtonPressed(Button.B, function on_button_pressed_b() {
    
    if (start == 0) {
        start = 1
    } else {
        start = 0
    }
    
})
//  The number of steps increments by 1 every time a step is detected
input.onGesture(Gesture.Shake, function on_gesture_shake() {
    
    if (start == 1) {
        step += 1
    }
    
})
//  Show the number of steps (LEDs)
basic.forever(function on_forever() {
    basic.showNumber(step)
})
