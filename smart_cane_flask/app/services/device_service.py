from datetime import datetime


def get_device_status():

    """
    Temporary simulated cane data.
    Replace this implementation when real hardware is connected.
    """

    return {
        "connected": False,
        "battery": None,
        "obstacle_detected": False,
        "distance": None,
        "gps_available": False,
        "last_updated": datetime.now().strftime("%H:%M:%S"),
        "mode": "simulation"
    }