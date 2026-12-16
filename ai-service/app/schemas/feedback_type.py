from enum import Enum

class FeedbackType(str, Enum):
    JUST_RIGHT = "JUST_RIGHT"
    TOO_COLD = "TOO_COLD"
    TOO_WARM = "TOO_WARM"
    NOT_SUITABLE = "NOT_SUITABLE"
