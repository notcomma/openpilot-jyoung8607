from dataclasses import dataclass, field
from typing import Dict, List, Union
from selfdrive.car import dbc_dict
from selfdrive.car.docs_definitions import CarHarness, CarInfo, CarParts


class CANBUS:
  pt = 0
  cam = 2


class CAR:
  OCTANE_MK1 = "PSYONIX OCTANE 1ST GEN"


@dataclass
class PsyonixCarInfo(CarInfo):
  package: str = "Fictional"
  car_parts: CarParts = field(default_factory=CarParts.common([CarHarness.psyonix]))


CAR_INFO: Dict[str, Union[PsyonixCarInfo, List[PsyonixCarInfo]]] = {
  CAR.OCTANE_MK1: [
    PsyonixCarInfo("Psyonix Octane 2015-23"),
  ],
}


DBC = {
  CAR.OCTANE_MK1: dbc_dict('psyonix', None),
}
