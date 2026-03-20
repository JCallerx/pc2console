import time
import XInput
from pynput.mouse import Controller, Button
import keyboard

mouse = Controller()
script_active = True
toggle_cooldown = 0
DEADZONE = 0.2
SENSITIVITY = 15

def get_mouse_delta(axis_value):
    val = axis_value / 32768.0
    if abs(val) < DEADZONE: return 0
    return int(val * SENSITIVITY)

while True:
    # Wait for Bluetooth controller to connect
    if not XInput.get_connected()[0]:
        time.sleep(1)
        continue

    state = XInput.get_state(0)
    buttons = state.Gamepad.wButtons

    # Manual Toggle (Hold START + BACK to pause script for games)
    if (buttons & XInput.XINPUT_GAMEPAD_START) and (buttons & XInput.XINPUT_GAMEPAD_BACK):
        if time.time() > toggle_cooldown:
            script_active = not script_active
            toggle_cooldown = time.time() + 1 

    if script_active:
        # Mouse Movement (Left Stick)
        dx = get_mouse_delta(state.Gamepad.sThumbLX)
        dy = get_mouse_delta(state.Gamepad.sThumbLY) * -1
        if dx != 0 or dy != 0: mouse.move(dx, dy)

        # Left Click (Right Bumper)
        if buttons & XInput.XINPUT_GAMEPAD_RIGHT_SHOULDER:
            mouse.press(Button.left)
        else:
            mouse.release(Button.left)

        # On-Screen Keyboard (Y Button)
        if buttons & XInput.XINPUT_GAMEPAD_Y:
            keyboard.send('windows+ctrl+o')
            time.sleep(0.5)

    time.sleep(0.01)