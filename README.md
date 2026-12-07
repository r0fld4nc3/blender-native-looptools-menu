# LoopTools Menu (Native)

Brings back the **LoopTools** right-click menu for Blender's native, built-in LoopTools operators.

Starting with Blender 5.2, LoopTools is being rewritten as native C operators. They're faster, but the convenient LoopTools submenu in the Edit Mode context menu went missing. This add-on adds it back.

It doesn't reimplement anything. Each entry calls Blender's own operator directly, so the **Redo panel** (F9 keybind by default) works as usual.

## Example: To Circle

| Before | After |
| :---: | :---: |
| ![Faces selected before To Circle](media/example_before_circle.png) | ![Same faces after To Circle, with the LoopTools (Native) menu open](media/example_after_circle.png) |

All options stay adjustable afterwards in the **Redo panel**:

![To Circle Redo panel](media/example_redo_circle.png)

## Requirements

- Blender **5.2** or newer

## Installation

### GitHub

1. Download the latest `.zip` from [Releases](https://github.com/r0fld4nc3/blender-native-looptools-menu/releases).
2. In Blender, drag and drop the `.zip` into the window, or go to **Edit > Preferences > Get Extensions > ⌄ > Install from Disk...**

### Remote Extension

* Follow the installation instructions [from the addons repository](https://github.com/r0fld4nc3/blender-addons-repo)

### Blender Extensions

Coming soon to [Blender Extensions](https://extensions.blender.org/).

## Usage

In **Edit Mode**, right-click in the 3D Viewport and open **LoopTools (Native)**.

The menu only shows operators that your version of Blender provides.

**Bridge** and **Loft** don't have native versions yet as of 5.3. Once Blender adds them natively, they'll show up if the internal names match, otherwise the add-on will receive an update to support them.

## Compatibility with LoopTools

This add-on doesn't conflict with the original [LoopTools](https://extensions.blender.org/add-ons/looptools/) extension. You can install both: the original uses its Python implementation, and this one uses Blender's native operators.

## License

[GPL-3.0-or-later](LICENSE)