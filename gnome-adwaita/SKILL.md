---
name: gnome-adwaita
metadata:
  author: razzeee
  source: https://github.com/razzeee/skills/tree/main/gnome-adwaita
description: Design, implement, and polish native GNOME interfaces with GTK 4 and libadwaita. Use for GNOME HIG decisions, GTK or Blueprint layouts, visual hierarchy, typography, adaptive navigation, animation, preferences, accessibility, or screenshot-based critique of a running app.
---

# GNOME and Adwaita interfaces

What does the person need to see together? Which action do they need there? Use those answers to choose a layout from the [GNOME Human Interface Guidelines](https://developer.gnome.org/hig/).

## Design and implementation

1. In an existing app, trace each entry point for the affected action to its window, template and data. Preserve those entry points. Follow the project's language, binding, UI format and translation conventions. If a before-and-after comparison would help, capture the affected state before editing.
2. Check the project's minimum GTK and libadwaita versions, target runtime and binding feature gates. Check `since` and `deprecated` in the [API reference](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1.10/) before choosing a widget or property. For a working example, see [Adwaita Demo](https://developer.gnome.org/hig/resources.html) or `demo/` at the matching [libadwaita tag](https://github.com/GNOME/libadwaita/tags).
3. Lay out the content at the narrowest supported width. Use [layouts and navigation](references/layouts.md) to choose the window structure, list or sidebar for the supported runtime. For item previews, row prefixes and standalone forms, use the [presentation patterns](references/presentation.md#items-and-actions). Choose [controls and feedback](references/interaction.md) for the item, view or window that the action affects.
4. Use the stock widget for the surrounding container. Connect buttons, menus and keyboard shortcuts for the same operation to one action so they share its enabled state. When labeling a setting, check [what belongs in the row title, value and subtitle](references/presentation.md#reading-order). The same reference covers contrast and keyboard focus.
5. Launch the app through its normal entry point. Complete the task with representative data. If the action is reversible, reverse it and check the restored state. If it can fail, test how the person recovers. Resize the same window and check that the current selection, edits and actions survive. Try the task with the keyboard and check the affected appearance and accessibility settings. For transitions, [check interruption and reduced motion](references/motion.md).

## Visual review

When checking UI copy, classify each English label by its role and check its [capitalization](references/presentation.md#ui-copy). Preserve user content and any wording the user specified exactly.

Review the supplied screenshot or [capture the running window](references/screenshots.md). For a question about one control, start with how it fits its container. For a button in open space, check [which collection it changes or which step it advances](references/interaction.md#place-the-action-with-its-subject). If you have the source or can use GTK Inspector, check which widget it is. Describe any visible difference from the stock widget for that container before discussing whether the control is needed. Keep unrelated parts of the view as they are.

If a widget clips or logs a warning, inspect its children and sizing rules. Check the warning in the matching upstream source before adding CSS or fixed dimensions. For a review, report the finding without editing. After a change, show the same state again and say what you checked.
