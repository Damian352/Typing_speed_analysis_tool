from enum import Enum
class Measurement(Enum):
    INTERVAL = "interval"
    DWELL_TIME = "dwell_time"
    FLIGHT_TIME = "flight_time"
    LATENCY_MEASUREMENT = "latency_measurement"
    UP_TO_UP_MEASUREMENT = "up to up measurement"


class Metric(Enum):
    BRAY_CURTIS_METRIC = "Bray Curtis metric"
    CHEBYSHEV_METRIC = "Chebyshev metric"
    EUCLIDEAN_METRIC = "Euclidean metric"
    MAHALANOBIS_METRIC = "Mahalanobis metric"
    MANHATTAN_METRIC = "Manhattan metric"


class Method(Enum):
    KNN_METHOD = "kNN method"

class AppWindow(Enum):
    ACQUISITION_PAGE = "Acquisition page"
    CLASSIFICATION_PAGE = "Classification page"
    HOME_PAGE = "Home page"

class EventType(Enum):
    PRESS = "Press"
    RELEASE = "Release"