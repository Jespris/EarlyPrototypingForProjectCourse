import time

import pygetwindow as pygw
# GitHub page for pygetwindow: https://github.com/asweigart/PyGetWindow
# useful for monitoring open(ing) windows, but titles are weird and comes with extra bloat, implemented weird.

def list_active_windows():
    all_titles = pygw.getAllTitles()
    print(all_titles)

    all_windows = pygw.getAllWindows()
    print(type(all_windows[0]))

    for window in all_windows:
        window_info(window)


def window_info(window: pygw.Win32Window):
    print(f"Name: {window.title}")  # titles are weird, not the application name (or ID) but the current state
    print(f"Active: {window.isActive}")
    print(f"Size: {window.box}")
    print(f"Visible?: {window.visible}")


def force_minimize_window(window: pygw.Win32Window):
    # possibility to minimize/maximize window
    try:
        window.minimize()
        print("Successfully minimized window")
    except:
        print(f"Failed to minimize {window}")


def track_new_windows():
    prev_windows = pygw.getAllWindows()

    while True:
        time.sleep(0.5)
        curr_windows = pygw.getAllWindows()
        [print(new_window.title) if new_window not in prev_windows else 0 for new_window in curr_windows]
        prev_windows = curr_windows


def main():
    # list_active_windows()
    track_new_windows()


if __name__ == "__main__":
    main()
