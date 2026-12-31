import os
import shutil

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Vte", "3.91")

from gi.repository import Gdk, GLib, Gtk, Pango, Vte

from . import config

PALETTE = [
    "#282a2e", "#e06c75", "#98c379", "#e5c07b",
    "#61afef", "#c678dd", "#56b6c2", "#dcdfe4",
    "#5c6370", "#e06c75", "#98c379", "#e5c07b",
    "#61afef", "#c678dd", "#56b6c2", "#ffffff",
]


class TerminalPage(Gtk.Box):
    def __init__(self):
        super().__init__(orientation=Gtk.Orientation.VERTICAL)
        settings = config.load()

        self.terminal = Vte.Terminal()
        self.terminal.set_hexpand(True)
        self.terminal.set_vexpand(True)
        self.terminal.set_scrollback_lines(int(settings["scrollback_lines"]))
        self.terminal.set_font(Pango.FontDescription.from_string(settings["font"]))

        foreground = Gdk.RGBA()
        background = Gdk.RGBA()
        foreground.parse("#d8dee9")
        background.parse("#111318")

        colors = []
        for value in PALETTE:
            color = Gdk.RGBA()
            color.parse(value)
            colors.append(color)

        self.terminal.set_colors(foreground, background, colors)
        self.terminal.set_audible_bell(False)
        self.terminal.set_scroll_on_keystroke(True)
        self.terminal.set_scroll_on_output(False)
        self.append(self.terminal)
        self._spawn_shell()

    def _spawn_shell(self):
        shell = os.environ.get("SHELL")
        if not shell or not os.path.isfile(shell):
            shell = shutil.which("bash") or shutil.which("sh") or "/bin/sh"

        def on_spawn(_terminal, _pid, error, _user_data):
            if error:
                print(f"CarTerminal: unable to start shell: {error}")

        self.terminal.spawn_async(
            Vte.PtyFlags.DEFAULT,
            os.path.expanduser("~"),
            [shell],
            None,
            GLib.SpawnFlags.DEFAULT,
            None,
            -1,
            None,
            on_spawn,
            None,
        )

    def copy(self):
        if self.terminal.get_has_selection():
            self.terminal.copy_clipboard()

    def paste(self):
        self.terminal.paste_clipboard()

    def select_all(self):
        self.terminal.select_all()
