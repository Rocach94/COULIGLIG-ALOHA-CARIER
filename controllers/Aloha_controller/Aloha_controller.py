from controller import Robot, Keyboard

# Create robot instance
robot = Robot()
TIME_STEP = int(robot.getBasicTimeStep())

# -----------------------------
# Get motors
# -----------------------------
left_motor = robot.getDevice("left_motor")
right_motor = robot.getDevice("right_motor")

# Velocity control mode
left_motor.setPosition(float('inf'))
right_motor.setPosition(float('inf'))
left_motor.setVelocity(0.5)
right_motor.setVelocity(0.5)

# -----------------------------
# Enable keyboard
# -----------------------------
keyboard = Keyboard()
keyboard.enable(TIME_STEP)

# -----------------------------
# Speed configuration
# -----------------------------
MAX_SPEED = min(left_motor.getMaxVelocity(), right_motor.getMaxVelocity())
LINEAR_SPEED = 0.1 * MAX_SPEED
TURN_SPEED = 0.1 * MAX_SPEED

def get_keys():
    pressed = set()
    key = keyboard.getKey()
    while key != -1:
        pressed.add(key)
        key = keyboard.getKey()
    return pressed

# -----------------------------
# Control Loop
# -----------------------------
while robot.step(TIME_STEP) != -1:
    keys = get_keys()

    left_speed = 0.0
    right_speed = 0.0

    # Direction keys
    forward  = Keyboard.UP in keys or ord('W') in keys or ord('w') in keys
    backward = Keyboard.DOWN in keys or ord('S') in keys or ord('s') in keys
    turn_left  = Keyboard.LEFT in keys or ord('A') in keys or ord('a') in keys
    turn_right = Keyboard.RIGHT in keys or ord('D') in keys or ord('d') in keys
    stop = ord(' ') in keys

    # -----------------------------
    # Differential Drive Logic
    # -----------------------------
    if forward:
        left_speed = LINEAR_SPEED
        right_speed = LINEAR_SPEED
    elif backward:
        left_speed = -LINEAR_SPEED
        right_speed = -LINEAR_SPEED
    elif turn_left:
        left_speed = -TURN_SPEED
        right_speed = TURN_SPEED
    elif turn_right:
        left_speed = TURN_SPEED
        right_speed = -TURN_SPEED
    elif stop:
        left_speed = 0.0
        right_speed = 0.0

    # Apply motor speeds
    left_motor.setVelocity(left_speed)
    right_motor.setVelocity(right_speed)
