"""Capture a Python GTK eval app's window on the current display.

Usage: python capture.py app.py WIDTH HEIGHT light|dark output.png
Run the same command for each design in an isolated graphical session.
"""

import argparse
import os
from pathlib import Path
import runpy
import sys
import traceback

import gi

gi.require_version("Adw", "1")
gi.require_version("Gtk", "4.0")
gi.require_version("Graphene", "1.0")
from gi.repository import Adw, Gio, GLib, Graphene, Gtk


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("app", type=Path)
    parser.add_argument("width", type=int)
    parser.add_argument("height", type=int)
    parser.add_argument("appearance", choices=("light", "dark"))
    parser.add_argument("png", type=Path)
    interaction = parser.add_mutually_exclusive_group()
    interaction.add_argument("--text", help="Set the text in the window's single visible entry")
    interaction.add_argument("--action", help="Activate a window action, e.g. win.remove-middle")
    args = parser.parse_args()
    app_path = args.app.resolve()
    png = args.png.resolve()
    window = None
    success = False

    def capture():
        nonlocal success
        try:
            width, height = window.get_width(), window.get_height()
            if (width, height) != (args.width, args.height):
                raise ValueError(f"Window allocated {width}×{height}, expected {args.width}×{args.height}")
            paintable = Gtk.WidgetPaintable.new(window)
            snapshot = Gtk.Snapshot()
            paintable.snapshot(snapshot, width, height)
            bounds = Graphene.Rect().init(0, 0, width, height)
            texture = window.get_renderer().render_texture(snapshot.to_node(), bounds)
            if not texture.save_to_png(str(png)):
                raise OSError(f"Could not write {png}")
            success = True
        except Exception:
            traceback.print_exc()
        finally:
            window.get_application().quit()
        return GLib.SOURCE_REMOVE

    def interact():
        try:
            if args.text is not None:
                # Composite entries implement GtkEditable and own a GtkText;
                # target the outer editable once, rather than counting both.
                def entries(widget):
                    if widget.get_mapped():
                        if isinstance(widget, Gtk.Editable):
                            yield widget
                        else:
                            for child in widget:
                                yield from entries(child)
                field, = entries(window)
                field.grab_focus()
                field.set_text(args.text)
                field.set_position(-1)
            elif not window.activate_action(args.action, None):
                raise ValueError(f"No action {args.action}")
            GLib.timeout_add(800, capture)
        except Exception:
            traceback.print_exc()
            window.get_application().quit()
        return GLib.SOURCE_REMOVE

    def prepare():
        nonlocal window
        app = Gio.Application.get_default()
        if not isinstance(app, Gtk.Application):
            return GLib.SOURCE_CONTINUE
        window = app.get_active_window()
        if not window or not window.get_mapped():
            return GLib.SOURCE_CONTINUE
        style = Adw.StyleManager.get_default()
        style.set_color_scheme(Adw.ColorScheme.FORCE_DARK if args.appearance == "dark"
                               else Adw.ColorScheme.FORCE_LIGHT)
        window.set_default_size(args.width, args.height)
        GLib.timeout_add(800, interact if args.text is not None or args.action else capture)
        return GLib.SOURCE_REMOVE

    GLib.timeout_add(100, prepare)
    os.chdir(app_path.parent)
    sys.path.insert(0, str(app_path.parent))
    sys.argv = [str(app_path)]
    try:
        runpy.run_path(str(app_path), run_name="__main__")
    except SystemExit as error:
        if error.code:
            raise
    if not success:
        raise SystemExit("App exited without producing a capture")


if __name__ == "__main__":
    main()
