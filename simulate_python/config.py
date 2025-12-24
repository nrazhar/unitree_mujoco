ROBOT = "g1" # Robot name, "go2", "b2", "b2w", "h1", "go2w", "g1" 
# ROBOT_SCENE = "/home/azhar/ws/g1_sysID/unitree_mujoco/unitree_robots/g1/scene_23dof.xml" # Robot scene
ROBOT_SCENE = "/home/azhar/ws/g1_sysID/control/joint_control/g1_23dof_rev_1_0_SDK.xml" # Robot scene
DOMAIN_ID = 0 # Domain id
INTERFACE = "lo" # Interface 

USE_JOYSTICK = 0 # Simulate Unitree WirelessController using a gamepad
JOYSTICK_TYPE = "xbox" # support "xbox" and "switch" gamepad layout
JOYSTICK_DEVICE = 0 # Joystick number

PRINT_SCENE_INFORMATION = True # Print link, joint and sensors information of robot
ENABLE_ELASTIC_BAND = False # Virtual spring band, used for lifting h1

SIMULATE_DT = 0.0025  # Need to be larger than the runtime of viewer.sync()
VIEWER_DT = 0.02  # 50 fps for viewer
