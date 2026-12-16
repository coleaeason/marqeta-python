from enum import Enum


class TransitTransportationMode(str, Enum):
    BUS = "BUS"
    CABLE_CAR = "CABLE_CAR"
    COACH = "COACH"
    INTER_CITY = "INTER_CITY"
    LOCOMOTIVE = "LOCOMOTIVE"
    PARA_TRANSIT = "PARA_TRANSIT"
    PARKING = "PARKING"
    POWERED_MOTOR_VEHICLE = "POWERED_MOTOR_VEHICLE"
    SELF_DRIVE_VEHICLE = "SELF_DRIVE_VEHICLE"
    TAXI = "TAXI"
    TOLL = "TOLL"
    TRAILER = "TRAILER"
    TRAIN = "TRAIN"
    WATER_BORNE_VEHICLE = "WATER_BORNE_VEHICLE"

    def __str__(self) -> str:
        return str(self.value)
