from window_management import open_apod_window

def select_location(location):
    if location in ["Moon", "Outer Space", "Mars"]:
        open_apod_window(location)