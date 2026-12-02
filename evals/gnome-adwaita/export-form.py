"""Screen under review in the export disclosure case."""

import gi

gi.require_version("Adw", "1")
gi.require_version("Gtk", "4.0")
from gi.repository import Adw, Gtk


def activate(app):
    form = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
    for edge in ("top", "bottom", "start", "end"):
        getattr(form, f"set_margin_{edge}")(18)

    group = Adw.PreferencesGroup(title="Export")
    group.add(Adw.EntryRow(title="Filename", text="Night Shift.pdf"))
    form.append(group)

    options = Gtk.Expander(label="More Options", expanded=True)
    options.set_child(Gtk.Entry(placeholder_text="Author", margin_top=6))
    form.append(options)

    view = Adw.ToolbarView(content=form)
    view.add_top_bar(Adw.HeaderBar())
    window = Adw.ApplicationWindow(application=app, title="Export Document", content=view)
    window.present()


app = Adw.Application(application_id="org.example.ExportReview")
app.connect("activate", activate)
app.run(None)
