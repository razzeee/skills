# Visual comparisons

Resolve fixture paths in `evals.json` relative to this directory.

Run each prompt from `evals.json` in two fresh sessions. To test a revision, use the original skill in one session and the revised skill in the other. To test the skill itself, compare it with a session without a design skill. Use the same model, tools, prompt, fixtures and capture instructions. Give both sessions a chance to inspect their work. Keep `expectations` for grading.

Grade both reviews against the same expectations. The Export case includes the form's source and screenshot. To capture it again, run `python capture.py export-form.py 380 280 light export-form.png` from this directory.

For build cases, keep each runnable `app.py` and its images in a separate output directory. For the reader, copy `field-notes.json` alongside the app.

Use the same GTK runtime, locale, font settings, renderer, and scale factor for both. `capture.py` starts the actual Python app, sizes its active `Gtk.ApplicationWindow`, and saves its rendered contents. From each output directory on a working GTK display, run the matching pair:

```sh
# Field Notes
python "$evals/capture.py" app.py 900 560 light wide.png
python "$evals/capture.py" app.py 360 560 light narrow.png

# Transfers
python "$evals/capture.py" app.py 520 460 light light.png
python "$evals/capture.py" app.py 520 460 dark dark.png

# Pigment Shelf
python "$evals/capture.py" app.py 760 540 light wide.png
python "$evals/capture.py" app.py 360 540 light narrow.png

# Quiet Hours
python "$evals/capture.py" app.py 420 520 light light.png
python "$evals/capture.py" app.py 420 520 dark dark.png

# Call Sheet
python "$evals/capture.py" app.py 390 480 light matches.png --text mi
python "$evals/capture.py" app.py 390 480 light none.png --text xyz

# Rename
python "$evals/capture.py" app.py 400 440 dark collision.png --text 'North Pier.flac'
python "$evals/capture.py" app.py 400 440 dark corrected.png --text 'Salt Air.flac'

# Soundcheck: wire win.remove-middle to the same operation as removing Lantern Room in the UI.
python "$evals/capture.py" app.py 400 480 light full.png
python "$evals/capture.py" app.py 400 480 light removed.png --action win.remove-middle
```

Set `evals` to the absolute path of this directory. `--text` edits the single visible entry after the window is mapped; `--action` invokes an existing GTK action. The driver lets the window render again before saving. For each interactive case, also exercise the visible control and its recovery path: a screenshot of a disabled button alone doesn't establish that pressing Enter is safe.

On headless Linux with Mutter, prefix each command with `dbus-run-session -- mutter --headless --no-x11 --virtual-monitor 1280x900 --` in an isolated `XDG_RUNTIME_DIR`. Capture only one app instance per session so activation cannot hand off to another process.

Open the corresponding PNGs side by side at the same scale. Check filenames, dimensions, data, selection, and appearance before judging design. A missing or mismatched image is an incomplete pair; correct it before comparing. Exercise each prompt's actions in the running apps separately from visual judgment. For each pair, ask: What reads first? Are supporting details grouped with their item? Is the next action clear? Record a concrete difference, or a tie; producing a PNG is not evidence that one design looks better.

For Call Sheet, check the normal-size role text against its row background after any CSS opacity is applied. Use the effective foreground color or sample the solid interior of a rendered glyph, rather than its antialiased edge. Record the contrast ratio for each visible role.
