# Layouts and navigation

Use the [design principles](https://developer.gnome.org/hig/principles.html) to decide what to leave out before choosing a container. One view should answer one question. Keep hierarchies shallow. A flat set of collections, each opening an item, is easier to retrace than nested sidebars or a stack of dialogs.

## Pick the pattern by what changes

| What the person does | Pattern and implementation |
| --- | --- |
| Open an item and return to the collection | [Browsing](https://developer.gnome.org/hig/patterns/nav/browsing.html): push an `AdwNavigationPage` onto `AdwNavigationView`. Give each page a title and an appropriate header. Use the standard Back affordance at the start; preserve selection and scroll on return. |
| Switch among a few permanent peers | [View switcher](https://developer.gnome.org/hig/patterns/nav/view-switchers.html): about 3–5 short noun labels, an `AdwViewStack` and `AdwViewSwitcher`. At narrow widths use `AdwViewSwitcherBar` at the bottom with the same stack. |
| Switch often among many locations, conversations, or folders | [Navigation sidebar](https://developer.gnome.org/hig/patterns/nav/sidebars.html): `AdwNavigationSplitView` with a sidebar page and a content page. Put each pane's controls above that pane. Selecting an item opens content even when collapsed; Back returns to the list. |
| Consult tools or metadata for the current item | [Utility pane](https://developer.gnome.org/hig/patterns/containers/utility-panes.html): `AdwOverlaySplitView`. It can overlay or hide without replacing the document. Put subordinate information on the end side; provide a visible toggle and F9 when toggleable. |
| Open and close independent documents | [Tabs](https://developer.gnome.org/hig/patterns/nav/tabs.html): `AdwTabView` plus `AdwTabBar`, or `AdwTabOverview` on narrow screens. Keep identifying text first in each label. Support switching, closing, and creating tabs by keyboard. Tabs are user-managed, unlike fixed views. |
| Locate an item in a large collection | [Search](https://developer.gnome.org/hig/patterns/nav/search.html): `GtkSearchBar` and `GtkSearchEntry`; offer the header toggle, Ctrl+F and type-to-search where typing isn't already input. Filter as the person types, show no-match feedback, and retain a way to browse. Finding text *inside* the current document instead moves to/highlights matches. |

Use [independent resizable primary windows](https://developer.gnome.org/hig/patterns/containers/windows.html) for independent work. Keep the main task in the window; parent secondary surfaces to the window they affect. Preferences belong in `AdwPreferencesDialog` on 1.5+, with pages only if needed, groups named for the task, and rows for the settings. Use a small [popover](https://developer.gnome.org/hig/patterns/containers/popovers.html) anchored to a button for related local options; Esc dismisses it.

On libadwaita 1.4 or later, a typical primary window uses an `AdwToolbarView` as its `AdwApplicationWindow` content. Add an `AdwHeaderBar` as a top bar and set the main view as the toolbar view's content.

In the [header bar](https://developer.gnome.org/hig/patterns/containers/header-bars.html), place New/Open/Back at the start, the view title or switcher in the center, and menus at the end. Leave draggable space. Use flat, usually symbolic buttons with tooltips. Update controls for the current view; move infrequent actions into the menu instead of filling the header.

Keep the current item identifiable after the sidebar collapses or its heading scrolls away. Use the item title in the header if it would otherwise disappear.

Libadwaita 1.9 introduced [`AdwSidebar`](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1.10/class.Sidebar.html) for navigation in a split view. If the binding exposes it, append an `AdwSidebarSection` containing `AdwSidebarItem` objects. Connect the sidebar's `activated` signal to open the item, even if it is already selected. In Python, `hasattr(Adw, "Sidebar")` lets the same app fall back to a `GtkListBox` styled `navigation-sidebar` on older versions. Connect `row-activated` there. Test Back followed by activating the same row on both paths.

Give each destination one horizontal row. Align the title to the start. If titles alone do not distinguish the destinations, add a short detail such as the folder name on the same line. Use the collection's artwork when it helps people recognize an item. Use text for content that has no artwork. Put longer details on the destination page.

## Choose how the content reads

- [Boxed lists](https://developer.gnome.org/hig/patterns/containers/boxed-lists.html) suit small, fairly static groups of settings or actions. Use `AdwPreferencesGroup` even outside preferences, or use a `GtkListBox` with `boxed-list` and selection disabled. Both accept the same [rows](interaction.md#match-the-control-to-the-decision). To emphasize a read-only value on libadwaita 1.4 or later, give its `AdwActionRow` the [`.property` class](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1.10/style-classes.html#property-rows). Activate a control from the whole row; give keyboard focus to the control just once. A navigation row has a trailing `go-next-symbolic`.
- For a short list of jobs, put all jobs in one boxed `GtkListBox`. Put progress and its controls inside the affected row. Assistive technology can identify each `GtkListBoxRow` as a list item. Styling a `GtkBox` as a card does not give it that role.
- [List and column views](https://developer.gnome.org/hig/patterns/containers/list-column-views.html) suit large or changing sets: use `GListModel`, a GTK selection model, and a factory. Use `GtkListView` for simple rows and `GtkColumnView` when comparing or sorting several attributes matters. Sort by what helps the task and signal the active sort. On narrow screens retain essential fields in a row or detail view.
- [Grid views](https://developer.gnome.org/hig/patterns/containers/grid-views.html) suit items recognized by image. Use `GtkGridView` with meaningful thumbnails, reflow columns, and avoid rows so wide they are difficult to scan. List and grid presentations can share a model.
- [Selection and edit modes](https://developer.gnome.org/hig/patterns/containers/selection-mode.html): reserve selection mode for frequent batch operations with several available actions. Show the count and Cancel in the header, actions at the bottom, and a keyboard/touch path into selection. Edit mode exposes a few per-item operations during a distinct task such as rearranging a playlist. For a single occasional action, an item menu is simpler.

List and grid views reuse widgets for different items. With [`GtkSignalListItemFactory`](https://docs.gtk.org/gtk4/class.SignalListItemFactory.html), create the widget in `setup` and bind it to the current item in `bind`. Remove that item's bindings and disconnect its signal handlers in `unbind`. To test, scroll until the row shows a different item. Update the old item and check that the visible row stays unchanged.

## Resize by content, not device name

Support a [1024×600 desktop display](https://developer.gnome.org/hig/guidelines/adaptive.html); phone-suitable apps should scale to 360×294. These are available-display targets, not default window sizes. Check short heights as well as narrow widths. Allow vertical scrolling and label wrapping. Cap the line length of prose and the width of settings groups with `AdwClamp` rather than stretching rows across a maximized window.

For 1.4+, add an `AdwBreakpoint` to the window or a breakpoint bin. Pick the threshold where the *content* stops fitting, using `sp` when text scaling should affect the switch. Set the supported minimum width/height on the breakpoint container, since breakpoints disable automatic minimum-size negotiation there. Change `collapsed`, switcher visibility, or toolbar placement; shrinking the window should not discard an edit or strand the user. Test just above and below the threshold with long labels and large text. See [adaptive layouts with GtkBuilder examples](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1.10/adaptive-layouts.html) and the [navigation guidelines](https://developer.gnome.org/hig/guidelines/navigation.html).
