# Appearance, writing, and accessible input

## Reading order

Use representative content, including long names. Give the primary content the most space or the strongest text style. Align values people need to compare. Put details beside the item they describe and leave more space between groups than within them. Align prose to the start and limit its line length.

A heading can give the size of a collection. When position matters, show the position number beside each title in dimmer text. Update the numbers after removal or Undo. Omit decorative position numbers. Keep numbers people use to identify items, such as catalog numbers.

In a settings row, let the title name the setting and the control show its value. Read those together before adding a subtitle. If another setting changes what that value means, show the missing context beside the value and update it when either setting changes. For example, an end time earlier than its start needs a day as well as a clock time.

When a value opens a picker, use a standard button with a visible background in its resting state. Check that the editable value stands apart from explanatory text in light and dark appearances.

Check the [contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) of text people need to search, compare or act on. Measure against its rendered background, including opacity. Aim for at least 4.5:1 for normal text and 3:1 for large text. If a stock subtitle is too faint, use a theme-aware body label and distinguish the title by weight.

## Items and actions

- In a compact list of file operations, use a file-type symbolic icon for each row prefix. Center the icons on equal circular backgrounds so the filenames line up. Check that the circles remain visible in light and dark appearances.
- When people choose by color, give the samples most of the space. Put the names below the samples in a grid. Reduce the column count as the window narrows so the samples remain broad patches of color. Mark the selected sample on the patch itself. Beside the selected name and value, show a small round sample. Bind it and the clipboard action to the same selection. Use `edit-copy-symbolic` for the copy button and name the value it copies for assistive technology.
- When a row identifies a person, prefix their full name with an `AdwAvatar`. Use their photo if supplied, or initials derived from the name. Keep the role readable beside the name when people search by role.
- When removing an entry from a collection, keep the underlying item and its entries in other collections. Use `user-trash-symbolic` on the row button and give it an accessible name that identifies the item. In an ordered collection, Undo restores the entry at its original position.
- In a standalone form that acts on one file, identify the file above the field. A large, thin file outline in the theme foreground works without a colored badge. Center the pill-shaped primary button below the field when it is the only command there. A form anchored to an already visible item can use that context instead.

## Toolkit choices

- **Style:** Let GTK and Adwaita supply spacing within widgets, focus rings, radii, system font, and state colors. Start with [style classes](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1.10/style-classes.html); for custom drawing or CSS, use [semantic colors](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1.10/css-variables.html) supported by the target version, including paired foreground/background colors. The [GNOME palette](https://developer.gnome.org/hig/reference/palette.html) is useful for artwork; a palette swatch is not a theme-aware foreground. Use whitespace and alignment before adding dividers or boxes.
- **Appearance settings:** Follow the system's light/dark preference via `AdwStyleManager`. If a per-app choice is justified, include System alongside Light and Dark. Check [high contrast](https://developer.gnome.org/hig/guidelines/ui-styling.html) and the system accent. Reinforce state with words, shape, or an icon, not color alone. Respect disabled animations.
- **Type and icons:** Use [type roles](https://developer.gnome.org/hig/guidelines/typography.html) such as `heading`, `body`, and `caption`, rather than fixed font sizes. Use a few levels with legible contrast. Choose [symbolic UI icons](https://developer.gnome.org/hig/guidelines/ui-icons.html) for familiar actions; browse Icon Library, and bundle non-toolkit icons as resources. Use text for ambiguous actions. Symbolics are drawn on a 16×16 grid; a full-color launcher icon has a different purpose.
- **Words:** Follow [GNOME writing style](https://developer.gnome.org/hig/guidelines/writing-style.html): short, familiar task language; header capitalization for titles, buttons, switches, menu commands; sentence capitalization for explanatory text and sentence-like controls. “Save As…” needs further input; “Preferences” simply opens a surface. Use the ellipsis character. Avoid a trailing period on a standalone label. Translate whole strings, use plural-aware messages for counts, and allow for expansion. Use start/end positioning so RTL reads naturally.
- **Keyboard:** Use the [standard shortcuts](https://developer.gnome.org/hig/reference/keyboard.html) for actions the app implements. Reserve Super for the system. Keep shortcuts discoverable through menus or the shortcuts dialog. [Mnemonics](https://developer.gnome.org/hig/guidelines/keyboard.html) for labeled controls are separate from accelerators. Walk the task with Tab/Shift+Tab, arrows, Space/Return and Esc; check visible focus, its order, and where it goes after a page change. Provide a keyboard alternative to dragging.
- **Pointer and touch:** Make the row or label activate its control for a generous target. Offer a visible path for actions normally reached by hover, secondary click, long press, or swipe. Scrolling, dragging and zooming should follow the [input conventions](https://developer.gnome.org/hig/guidelines/pointer-touch.html); leave three/four-finger and top/bottom screen-edge gestures to the system.
- **Assistive technology:** Prefer native controls with working roles, names, values, and states. Associate each field with its label; give icon-only buttons a short accessible name. Ensure changing status is perceivable without sight. [Check accessibility](https://developer.gnome.org/hig/guidelines/accessibility.html) with GTK Inspector, large text, high contrast, a keyboard-only pass, and Orca for the affected flow when available. With an on-screen keyboard, the field and the action to complete it must remain reachable.

## App identity

When creating an identity, pick a [short, pronounceable name](https://developer.gnome.org/hig/guidelines/app-naming.html), usually one or two nouns that suggest a useful visual metaphor. Check for collisions; keep toolkit names, slogans, and implementation details out of the name. Preserve an existing identity unless changing it is part of the task.

Pair it with a distinct [app icon](https://developer.gnome.org/hig/guidelines/app-icons.html): start from the GNOME 128×128 template, align the silhouette to the baseline, use simple shapes and restrained depth, and check legibility at 32px. Provide a related symbolic variant; App Icon Preview can export both. Leave external shadows to the shell.
