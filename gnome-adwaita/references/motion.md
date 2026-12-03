# Motion and state changes

**Revealing details.** Use the disclosure widget's built-in transition. For a custom details area, use `GtkRevealer`.

**Changing a button's contents.** Keep the same button so it retains keyboard focus. Bazaar's [favorite button](https://gitlab.gnome.org/World/bazaar/-/blob/58d5e1bf4ef15449c51521a42e70f8a3d2797266/src/bz-favorite-button.blp#L16-46) uses a `GtkRevealer` to show the count and a `GtkStack` to crossfade to a spinner.

**Opening a thumbnail.** If a zoom helps identify which thumbnail opened, start it at that thumbnail's bounds. If the user closes the viewer during the zoom, reverse it from the image's current size and position. Bazaar's [viewer](https://gitlab.gnome.org/World/bazaar/-/blob/58d5e1bf4ef15449c51521a42e70f8a3d2797266/src/bz-screenshot-page.c#L125-167) uses a spring for the zoom and a fade for reduced motion. [Closing during the fade](https://gitlab.gnome.org/World/bazaar/-/blob/58d5e1bf4ef15449c51521a42e70f8a3d2797266/src/bz-screenshot-page.c#L274-295) starts at the current opacity.

**Updating a progress bar.** Store each fraction as the operation reports it. If updates arrive in jumps, animate the bar from its displayed value to the new fraction. If another update arrives during a spring animation, keep the current velocity. On reset, show the new fraction without animating backwards. See [Bazaar's progress bar](https://gitlab.gnome.org/World/bazaar/-/blob/58d5e1bf4ef15449c51521a42e70f8a3d2797266/src/bz-progress-bar.c#L145-187).

On GTK 4.22 or later, check [`gtk-interface-reduced-motion`](https://docs.gtk.org/gtk4/property.Settings.gtk-interface-reduced-motion.html) before using a custom zoom or slide. Use a fade or skip the movement when the user requests reduced motion. When animations are off, apply the final state without waiting for a frame. Pause [automatic carousel advances](https://gitlab.gnome.org/World/bazaar/-/blob/58d5e1bf4ef15449c51521a42e70f8a3d2797266/src/bz-featured-carousel.c#L151-221) under reduced motion or while the carousel contains keyboard focus. Keep Previous and Next available.

In the running app, reverse the action before the transition ends. Repeat with reduced motion, then with animations off, where supported. Check the final value, keyboard focus, and which actions still work. Record the interaction if the change affects timing. Still images of the start and end won't show a jump halfway through.
