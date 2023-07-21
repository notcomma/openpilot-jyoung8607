from selfdrive.car import dbc_dict


class CANBUS:
  pt = 0
  cam = 2


class CAR:
  OCTANE_MK1 = "PSYONIX OCTANE 1ST GEN"


DBC = {
  CAR.OCTANE_MK1: dbc_dict('psyonix', None),
}
