from converter import cli
from gui import launch_gui
import sys


def main():
    if len(sys.argv) == 1 or sys.argv[1] == "--gui":
        launch_gui()
    else:
        cli.run()


if __name__ == "__main__":
    main()
