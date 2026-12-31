import gi

gi.require_version("Gtk", "4.0")

from gi.repository import Gdk, Gtk

from .terminal import TerminalPage

CSS = """
window { background: #111318; color: #e6eaf2; }
headerbar { background: #191c23; color: #e6eaf2; border: 0; min-height: 48px; }
headerbar button { color: #d8dee9; }
notebook { background: #111318; }
notebook > header { background: #191c23; border: 0; }
notebook tab { background: #20242d; color: #aab2c0; padding: 7px 12px; }
notebook tab:checked { background: #111318; color: #ffffff; }
"""


class CarTerminalWindow(Gtk.ApplicationWindow):
    def __init__(self, application):
        super().__init__(application=application, title="CarTerminal")
        self.set_default_size(1050, 680)
        self.set_size_request(600, 380)

        provider = Gtk.CssProvider()
        provider.load_from_data(CSS.encode())
        display = Gdk.Display.get_default()
        Gtk.StyleContext.add_provider_for_display(
            display, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        self.set_child(outer)

        header = Gtk.HeaderBar()
        header.set_show_title_buttons(True)
        title = Gtk.Label(label="CarTerminal")
        title.add_css_class("title")
        header.set_title_widget(title)

        new_button = Gtk.Button(label="+")
        new_button.set_tooltip_text("New tab (Ctrl+Shift+T)")
        new_button.connect("clicked", lambda *_: self.new_tab())
        header.pack_start(new_button)

        copy_button = Gtk.Button(label="Copy")
        copy_button.connect("clicked", lambda *_: self._active_action("copy"))
        header.pack_end(copy_button)

        paste_button = Gtk.Button(label="Paste")
        paste_button.connect("clicked", lambda *_: self._active_action("paste"))
        header.pack_end(paste_button)

        outer.append(header)

        self.notebook = Gtk.Notebook()
        self.notebook.set_scrollable(True)
        self.notebook.set_hexpand(True)
        self.notebook.set_vexpand(True)
        outer.append(self.notebook)

        self._install_shortcuts()
        self.new_tab()

    def new_tab(self):
        page = TerminalPage()
        index = self.notebook.append_page(page, self._tab_label(page))
        self.notebook.set_current_page(index)
        page.terminal.grab_focus()

    def _tab_label(self, page):
        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        label = Gtk.Label(label="Terminal")
        close = Gtk.Button.new_from_icon_name("window-close-symbolic")
        close.add_css_class("flat")
        close.set_tooltip_text("Close tab")
        close.connect("clicked", self._close_tab, page)
        row.append(label)
        row.append(close)
        return row

    def _close_tab(self, _button, page):
        index = self.notebook.page_num(page)
        if index >= 0:
            self.notebook.remove_page(index)
        if self.notebook.get_n_pages() == 0:
            self.close()

    def _active_page(self):
        page = self.notebook.get_nth_page(self.notebook.get_current_page())
        return page if isinstance(page, TerminalPage) else None

    def _active_action(self, action):
        page = self._active_page()
        if page:
            getattr(page, action)()

    def _install_shortcuts(self):
        keys = Gtk.EventControllerKey()
        keys.connect("key-pressed", self._on_key_pressed)
        self.add_controller(keys)

    def _on_key_pressed(self, _controller, keyval, _keycode, state):
        ctrl_shift = (
            state & Gdk.ModifierType.CONTROL_MASK
            and state & Gdk.ModifierType.SHIFT_MASK
        )
        if ctrl_shift and keyval in (Gdk.KEY_t, Gdk.KEY_T):
            self.new_tab()
            return True
        if ctrl_shift and keyval in (Gdk.KEY_w, Gdk.KEY_W):
            page = self._active_page()
            if page:
                self._close_tab(None, page)
            return True
        if ctrl_shift and keyval in (Gdk.KEY_c, Gdk.KEY_C):
            self._active_action("copy")
            return True
        if ctrl_shift and keyval in (Gdk.KEY_v, Gdk.KEY_V):
            self._active_action("paste")
            return True
        return False
