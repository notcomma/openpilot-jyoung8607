from cereal import car
from selfdrive.car import STD_CARGO_KG, get_safety_config
from selfdrive.car.interfaces import CarInterfaceBase
from selfdrive.car.psyonix.values import CAR


class CarInterface(CarInterfaceBase):
  @staticmethod
  def _get_params(ret, candidate, fingerprint, car_fw, experimental_long, docs):
    ret.carName = "psyonix"
    ret.radarUnavailable = True  # No radar point data available from the vehicle
    ret.safetyConfigs = [get_safety_config(car.CarParams.SafetyModel.psyonix)]
    ret.pcmCruise = True  # Cruise-enabled state is controlled by the vehicle
    ret.dashcamOnly = True  # Don't try to instantiate CarController or generate docs

    # Starter values for lateral tuning

    CarInterfaceBase.configure_torque_tune(candidate, ret.lateralTuning)  # Gets data from torque_data/*.yaml
    ret.steerActuatorDelay = 0.1
    ret.steerLimitTimer = 0.4
    ret.steerRatio = 15.6  # Let the params learner figure this out

    # Per-vehicle configuration, can also override lateral/longitudinal tuning defaults here if desired

    if candidate == CAR.OCTANE_MK1:
      ret.mass = 1397 + STD_CARGO_KG
      ret.wheelbase = 2.62

    else:
      raise ValueError(f"unsupported car {candidate}")

    ret.centerToFront = ret.wheelbase * 0.45
    return ret

  def _update(self, c):
    ret = self.CS.update(self.cp, self.cp_cam)
    events = self.create_common_events(ret)

    ret.events = events.to_msg()
    return ret

  def apply(self, c, now_nanos):
    return self.CC.update(c, self.CS, now_nanos)
