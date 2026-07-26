import os
import sys
import webbrowser
from threading import Timer

def open_browser():
    webbrowser.open("http://127.0.0.1:8000/")

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)

    Timer(3, open_browser).start()

    os.system(f'"{sys.executable}" manage.py runserver')


