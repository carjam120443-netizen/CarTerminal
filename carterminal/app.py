import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Vte", "3.91")

from gi.repository import Gtk
from .window import CarTerminalWindow


class CarTerminalApp(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="io.carson.carterminal")

    def do_activate(self):
        window = self.props.active_window
        if window is None:
            window = CarTerminalWindow(application=self)
        window.present()


def main():
    app = CarTerminalApp()
    app.run(None)
