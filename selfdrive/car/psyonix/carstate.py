import numpy as np
from cereal import car
from opendbc.can.parser import CANParser
from selfdrive.car.psyonix.values import DBC, CANBUS
from selfdrive.car.interfaces import CarStateBase


class CarState(CarStateBase):
  def update(self, pt_cp, cam_cp):
    ret = car.CarState.new_message()

    ret.wheelSpeeds = self.get_wheel_speeds(0., 0., 0., 0.)  # TODO: get from CAN
    ret.vEgoRaw = float(np.mean([ret.wheelSpeeds.fl, ret.wheelSpeeds.fr, ret.wheelSpeeds.rl, ret.wheelSpeeds.rr]))
    ret.vEgo, ret.aEgo = self.update_speed_kf(ret.vEgoRaw)
    ret.standstill = ret.vEgoRaw == 0

    ret.steeringAngleDeg = 0.  # TODO: get from CAN
    ret.steeringRateDeg = 0.  # TODO: get from CAN
    ret.steeringTorque = 0.  # TODO: get from CAN
    ret.steeringPressed = False  # TODO: get from CAN or calculate from ret.steeringTorque

    ret.gas = 0.  # TODO: percentage, get from CAN
    ret.gasPressed = ret.gas > 0
    ret.brake = 0.  # TODO: pressure, get from CAN
    ret.brakePressed = ret.brake > 0   # TODO: tune this if noisy, or use a separate CAN signal

    ret.doorOpen = False  # TODO: get from CAN
    ret.seatbeltUnlatched = False  # TODO: get from CAN
    ret.gearShifter = car.CarState.GearShifter.drive  # TODO: get from a DBC VAL map and shifter_values, like above
    ret.leftBlinker = False  # TODO: get from CAN
    ret.rightBlinker = False  # TODO: get from CAN

    ret.cruiseState.available = False  # TODO: get from CAN
    ret.cruiseState.enabled = False  # TODO: get from CAN
    ret.cruiseState.speed = 0.  # TODO: get from CAN

    return ret


  @staticmethod
  def get_can_parser(CP):
    signals = [
      # TODO: populate this with each signal that CarState depends on
      # example: ("SIGNAL", "MESSAGE"),
    ]

    checks = [
      # TODO: populate this with each message in signals[] above
      # example: ("MESSAGE", 100),
    ]

    return CANParser(DBC[CP.carFingerprint]["pt"], signals, checks, CANBUS.pt)

  @staticmethod
  def get_cam_can_parser(CP):
    signals = [
      # TODO: populate this with each signal that CarState depends on
      # example: ("SIGNAL", "MESSAGE"),
    ]

    checks = [
      # TODO: populate this with each message in signals[] above
      # example: ("MESSAGE", 100),
    ]

    return CANParser(DBC[CP.carFingerprint]["pt"], signals, checks, CANBUS.cam)
