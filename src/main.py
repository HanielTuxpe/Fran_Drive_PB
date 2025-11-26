"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣶⣿⣿⣷⣶⣄⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣰⣾⣿⣿⡿⢿⣿⣿⣿⣿⣿⣿⣿⣷⣦⡀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢀⣾⣿⣿⡟⠁⣰⣿⣿⣿⡿⠿⠻⠿⣿⣿⣿⣿⣧⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣾⣿⣿⠏⠀⣴⣿⣿⣿⠉⠀⠀⠀⠀⠀⠈⢻⣿⣿⣇⠀⠀⠀
⠀⠀⠀⠀⢀⣠⣼⣿⣿⡏⠀⢠⣿⣿⣿⠇⠀⠀⠀⠀⠀⠀⠀⠈⣿⣿⣿⡀⠀⠀
⠀⠀⠀⣰⣿⣿⣿⣿⣿⡇⠀⢸⣿⣿⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⡇⠀⠀
⠀⠀⢰⣿⣿⡿⣿⣿⣿⡇⠀⠘⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⢀⣸⣿⣿⣿⠁⠀⠀
⠀⠀⣿⣿⣿⠁⣿⣿⣿⡇⠀⠀⠻⣿⣿⣿⣷⣶⣶⣶⣶⣶⣿⣿⣿⣿⠃⠀⠀⠀
⠀⢰⣿⣿⡇⠀⣿⣿⣿⠀⠀⠀⠀⠈⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠁⠀⠀⠀⠀
⠀⢸⣿⣿⡇⠀⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠉⠛⠛⠛⠉⢉⣿⣿⠀⠀⠀⠀⠀⠀
⠀⢸⣿⣿⣇⠀⣿⣿⣿⠀⠀⠀⠀⠀⢀⣤⣤⣤⡀⠀⠀⢸⣿⣿⣿⣷⣦⠀⠀⠀
⠀⠀⢻⣿⣿⣶⣿⣿⣿⠀⠀⠀⠀⠀⠈⠻⣿⣿⣿⣦⡀⠀⠉⠉⠻⣿⣿⡇⠀⠀
⠀⠀⠀⠛⠿⣿⣿⣿⣿⣷⣤⡀⠀⠀⠀⠀⠈⠹⣿⣿⣇⣀⠀⣠⣾⣿⣿⡇⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣿⣦⣤⣤⣤⣤⣾⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠻⢿⣿⣿⣿⣿⣿⣿⠿⠋⠉⠛⠋⠉⠉⠁⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠁⠀⠀⠀⠀⠀⠀
"""

# ---------- IMPORTS ---------- #
from vex import *
import vex

brain=Brain()

# Robot configuration code
motor_threadmill = Motor(Ports.PORT3, GearSetting.RATIO_18_1, True)
motor_threadmill2 = Motor(Ports.PORT13, GearSetting.RATIO_18_1, True)
motor_threadmill3 = Motor(Ports.PORT14, GearSetting.RATIO_18_1, False)

# Robot configuration code
left_motor_a = Motor(Ports.PORT11, GearSetting.RATIO_18_1, True)
left_motor_b = Motor(Ports.PORT12, GearSetting.RATIO_18_1, True)
left_drive_smart = MotorGroup(left_motor_a, left_motor_b)
right_motor_a = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
right_motor_b = Motor(Ports.PORT2, GearSetting.RATIO_18_1, False)
right_drive_smart = MotorGroup(right_motor_a, right_motor_b)
drivetrain = DriveTrain(left_drive_smart, right_drive_smart, 319.19, 381, 106.67999999999999, MM, 0.5)
controller_1 = Controller(PRIMARY)


# wait for rotation sensor to fully initialize
wait(30, MSEC)

# define variables used for controlling motors based on controller inputs
drivetrain_l_needs_to_be_stopped_controller_1 = False
drivetrain_r_needs_to_be_stopped_controller_1 = False

# define a task that will handle monitoring inputs from controller_1
def rc_auto_loop_function_controller_1():
    global drivetrain_l_needs_to_be_stopped_controller_1, drivetrain_r_needs_to_be_stopped_controller_1, remote_control_code_enabled
    # process the controller input every 20 milliseconds
    # update the motors based on the input values
    while True:
        if remote_control_code_enabled:
            
            # calculate the drivetrain motor velocities from the controller joystick axies
            # left = axis3 + axis1
            # right = axis3 - axis1
            drivetrain_left_side_speed = controller_1.axis3.position() + controller_1.axis1.position()
            drivetrain_right_side_speed = controller_1.axis3.position() - controller_1.axis1.position()
            
            # check if the value is inside of the deadband range
            if drivetrain_left_side_speed < 5 and drivetrain_left_side_speed > -5:
                # check if the left motor has already been stopped
                if drivetrain_l_needs_to_be_stopped_controller_1:
                    # stop the left drive motor
                    left_drive_smart.stop()
                    # tell the code that the left motor has been stopped
                    drivetrain_l_needs_to_be_stopped_controller_1 = False
            else:
                # reset the toggle so that the deadband code knows to stop the left motor next
                # time the input is in the deadband range
                drivetrain_l_needs_to_be_stopped_controller_1 = True
            # check if the value is inside of the deadband range
            if drivetrain_right_side_speed < 5 and drivetrain_right_side_speed > -5:
                # check if the right motor has already been stopped
                if drivetrain_r_needs_to_be_stopped_controller_1:
                    # stop the right drive motor
                    right_drive_smart.stop()
                    # tell the code that the right motor has been stopped
                    drivetrain_r_needs_to_be_stopped_controller_1 = False
            else:
                # reset the toggle so that the deadband code knows to stop the right motor next
                # time the input is in the deadband range
                drivetrain_r_needs_to_be_stopped_controller_1 = True
            
            # only tell the left drive motor to spin if the values are not in the deadband range
            if drivetrain_l_needs_to_be_stopped_controller_1:
                left_drive_smart.set_velocity(drivetrain_left_side_speed, PERCENT)
                left_drive_smart.spin(FORWARD)
            # only tell the right drive motor to spin if the values are not in the deadband range
            if drivetrain_r_needs_to_be_stopped_controller_1:
                right_drive_smart.set_velocity(drivetrain_right_side_speed, PERCENT)
                right_drive_smart.spin(FORWARD)
        # wait before repeating the process
        wait(20, MSEC)

# define variable for remote controller enable/disable
remote_control_code_enabled = True

rc_auto_loop_thread_controller_1 = Thread(rc_auto_loop_function_controller_1)


# ---------- CLASSES ---------- #
class Franchesco:
    def __init__(self, brain):
        self.texto = "Franchesco"
        self.brain = brain
        brain.screen.clear_screen()

    def bandera(self, x_inicio, y_inicio):
        self.brain.screen.set_pen_width(9)

        self.brain.screen.set_pen_color(vex.Color.GREEN)
        self.brain.screen.draw_rectangle(x_inicio, y_inicio, 10, 30)
        
        self.brain.screen.set_pen_color(vex.Color.WHITE)
        self.brain.screen.draw_rectangle(x_inicio + 10, y_inicio, 10, 30)
        
        self.brain.screen.set_pen_color(vex.Color.RED)
        self.brain.screen.draw_rectangle(x_inicio + 20, y_inicio, 10, 30)

    def borrar(self, x_inicio, y_inicio):
        self.brain.screen.set_pen_color(vex.Color.BLACK)
        self.brain.screen.draw_rectangle(x_inicio, y_inicio, 30, 30)

    def letra(self, x_inicio, y_inicio, segmentos, color):
        self.brain.screen.set_pen_width(9)
        self.brain.screen.set_pen_color(color)
        
        for x1, y1, x2, y2 in segmentos:
            self.brain.screen.draw_line(x_inicio + x1, y_inicio + y1, x_inicio + x2, y_inicio + y2)
            wait(100, MSEC) 

    def franchesco(self):
        x_inicio, y_inicio = 50, 130 
        letras = {
            'F': [(0, 0, 0, -30), (0, -30, 20, -30), (0, -15, 15, -15)],
            'r': [(0, 0, 0, -30), (0, -30, 15, -30), (0, -15, 15, 0), (15, -30, 15, -15), (0, -15, 15, -15)],
            'a': [(0, 0, 15, -30), (15, -30, 30, 0), (5, -10, 20, -10)],
            'n': [(0, 0, 0, -30), (0, -30, 20, 0), (20, 0, 20, -30)],
            'c': [(20, 0, 0, 0), (0, 0, 0, -30), (0, -30, 20, -30)],
            'e': [(0, 0, 0, -30), (0, 0, 20, 0), (0, -15, 15, -15), (0, -30, 20, -30)],
            's': [(-10, 0, 10, 0), (10, 0, 10, -15), (10, -15, -10, -15), (-10, -15, -10, -30), (-10, -30, 10, -30)],
            'c': [(20, 0, 0, 0), (0, 0, 0, -30), (0, -30, 20, -30)],
            'o': [(0, 0, 20, 0), (0, 0, 0, -30), (20, 0, 20, -30), (0, -30, 20, -30)]
        }

        x_offset = 0
        for letra in "Francesco":
            self.letra(x_inicio + x_offset, y_inicio, letras[letra], vex.Color.WHITE) 
            x_offset += 35  

    def banderas(self):
        while True:
            
            for i in range(10):
                x1 = 50 + i * 40  
                self.bandera(x1, 20) 
                x2 = 50 + i * 40
                self.bandera(x2, 180)
                wait(100, MSEC)

            for i in range(10):
                x = 50 + i * 40
                self.borrar(x, 20)  
                self.borrar(x, 180)  
                wait(100, MSEC)

    def setup_name(self):
        self.franchesco()
        self.banderas()

# ---------- NUEVA THREADMILL ---------- #
class ThreadMill:

    def __init__(self, motor_main, motor_auto1, motor_auto2):
        # Motores asignados a la clase
        self.motor_main = motor_main
        self.motor_auto1 = motor_auto1
        self.motor_auto2 = motor_auto2

        # Parámetros configurables
        self.ford = 2.5         # vueltas automáticas

        # Posiciones programadas
        self.motor_pos_x = 375
        self.motor_pos_y = 550
        self.motor_pos_a = 0

    # ------------------- CONTROLES MANUALES -------------------
    def spin_forward(self):
        self.motor_main.spin(FORWARD, 60, PERCENT)

    def spin_reverse(self):
        self.motor_main.spin(REVERSE, 60, PERCENT)

    def stop_chain(self):
        self.motor_main.stop()

    # ------------------- AUTO MOTOR 2 -------------------
    def auto_spin_1(self):
        self.motor_auto1.spin_for(FORWARD, self.ford, TURNS, 80, PERCENT)
        wait(0.1, SECONDS)
        self.motor_auto1.spin_to_position(0, DEGREES, 100, PERCENT)

    # ------------------- POSICIONES MOTOR 3 -------------------
    def move_to_x_position(self):
        self.motor_auto2.spin_to_position(self.motor_pos_x, DEGREES, 100, PERCENT)

    def move_to_y_position(self):
        self.motor_auto2.spin_to_position(self.motor_pos_y, DEGREES, 100, PERCENT)

    def move_to_a_position(self):
        self.motor_auto2.spin_to_position(self.motor_pos_a, DEGREES, 100, PERCENT)

# ---------- MAIN FUNCTIONS ---------- #
# ---------- MAIN FUNCTIONS ---------- #
threadmill_system = ThreadMill(
    motor_threadmill,   # motor_main
    motor_threadmill2,  # motor_auto1
    motor_threadmill3   # motor_auto2
)


def pre_auton():
    pass


def driver_control():
    controller_1.screen.set_cursor(1, 1)
    controller_1.screen.print("Modo Driven")
    controller_1.buttonR2.pressed(threadmill_system.spin_forward)
    controller_1.buttonR1.pressed(threadmill_system.spin_reverse)
    controller_1.buttonB.pressed(threadmill_system.stop_chain)
    controller_1.buttonL1.pressed(threadmill_system.auto_spin_1)
    controller_1.buttonA.pressed(threadmill_system.move_to_a_position)
    controller_1.buttonX.pressed(threadmill_system.move_to_x_position)
    controller_1.buttonY.pressed(threadmill_system.move_to_y_position)


def autonomous():
    controller_1.screen.set_cursor(1, 1)
    controller_1.screen.print("Modo Auton")
    pass   # ← AQUÍ queda vacío, como lo pediste


control = Thread(driver_control)

franchesco = Franchesco(brain)
fran = Thread(franchesco.setup_name)

# COMPETITION FIXED
comp = Competition(driver_control, autonomous)

pre_auton()
