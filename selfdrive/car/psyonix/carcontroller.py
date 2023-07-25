from cereal import car
from opendbc.can.packer import CANPacker
#from common.numpy_fast import clip
#from common.realtime import DT_CTRL
#from selfdrive.car import apply_driver_steer_torque_limits
#from selfdrive.car.psyonix import psyonixcan
#from selfdrive.car.psyonix.values import CANBUS

VisualAlert = car.CarControl.HUDControl.VisualAlert
LongCtrlState = car.CarControl.Actuators.LongControlState


class CarController:
  def __init__(self, dbc_name, CP, VM):
    self.CP = CP
    self.packer_pt = CANPacker(dbc_name)

    self.apply_steer_last = 0
    self.frame = 0

  def update(self, CC, CS, now_nanos):
    can_sends = []

    # **** Steering Controls ************************************************ #

    # **** HUD Controls ***************************************************** #

    # **** Stock ACC Button Controls **************************************** #

    new_actuators = CC.actuators.copy()

    self.frame += 1
    return new_actuators, can_sends
