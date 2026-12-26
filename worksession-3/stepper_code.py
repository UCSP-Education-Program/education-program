import time
import board
import digitalio
from adafruit_motor import stepper

# Configure the delay between steps (controls speed)
DELAY = 0.01  

# Initialize the 4 control pins as DigitalInOut outputs
coils = (
    digitalio.DigitalInOut(board.D0),  # IN1
    digitalio.DigitalInOut(board.D1),  # IN2
    digitalio.DigitalInOut(board.D2),  # IN3
    digitalio.DigitalInOut(board.D3),  # IN4
)

for coil in coils:
    coil.direction = digitalio.Direction.OUTPUT

# Initialize StepperMotor. microsteps=None is mandatory for standard Digital IO pins
motor = stepper.StepperMotor(coils[0], coils[1], coils[2], coils[3], microsteps=None)

print("Starting stepper motor sequence...")

while True:
    # Rotate Forward 200 steps
    print("Moving Forward")
    for _ in range(200):
        motor.onestep(direction=stepper.FORWARD, style=stepper.DOUBLE)
        time.sleep(DELAY)
        
    time.sleep(1) # Pause for 1 second
    
    # Rotate Backward 200 steps
    print("Moving Backward")
    for _ in range(200):
        motor.onestep(direction=stepper.BACKWARD, style=stepper.DOUBLE)
        time.sleep(DELAY)
        
    time.sleep(1) # Pause for 1 second


