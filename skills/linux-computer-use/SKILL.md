---
name: linux-computer-use
description: Interact with a Linux desktop as a user would, on KDE Plasma under Wayland or XFCE under X11. Use it to test and verify GUIs and TUIs in a real window, and to find and focus windows, press keys, click, take screenshots, drive kitty, and measure sound.
---

# Control a Linux desktop

The user shares this desktop. Warn them before you start, touch only the windows you opened, and close only those. Keep screenshots and sockets in `/tmp/computer-use`.

## Know the session first

```bash
echo "$XDG_SESSION_TYPE $XDG_CURRENT_DESKTOP"
```

- `wayland KDE`: use KWin's D-Bus, `scripts/key.py` and Spectacle. `xdotool`, `wmctrl` and `maim` cannot reach native Wayland windows.
- `x11 XFCE`: use `wmctrl`, `xdotool`, `xwininfo` and `maim`.

A shell outside the GUI may report `tty` and an empty `DISPLAY`. On X11, export `DISPLAY=:0` before any X11 command.

## KDE Plasma on Wayland

### Find a window

Search by title. Each row starts with the window's match id, `0_{uuid}`:

```bash
busctl --user call org.kde.KWin /WindowsRunner org.kde.krunner1 Match s rats
```

Read a window's size, position, `pid` and `desktopFile`, which is its Wayland app id:

```bash
qdbus6 org.kde.KWin /KWin org.kde.KWin.getWindowInfo '{uuid}'
```

Two windows can share a title. Tell yours from the user's by `pid`.

### Press keys and click

`scripts/key.py` focuses the window, then runs each step. A step is a combo or key name (`alt+o`, `ctrl+v`, `enter`, `space`, `down`), `click:X,Y` or `move:X,Y`, or text in lowercase letters, digits and spaces. Pass the uuid with its braces. Coordinates are global, so add the window's `x` and `y`:

```bash
python3 ~/.claude/skills/linux-computer-use/scripts/key.py '{uuid}' click:1180,422 alt+o radio enter
```

It stops if the window loses the focus before a step, so nothing lands in another window. It needs write access to `/dev/uinput` and `python-evdev`. It moves the user's real pointer, and each run takes the focus from them.

Count volume or list steps from a known state, and check the result in a screenshot. A miscount looks like a bug.

### Take a screenshot

The user keeps working, so the active window may be theirs by the time you capture. Focus yours in the same command, with no wait between. Read the image, and delete it at once if it shows anything but your window:

```bash
python3 ~/.claude/skills/linux-computer-use/scripts/key.py '{uuid}' && spectacle --background --nonotify --activewindow --output /tmp/computer-use/shot.png
```

Spectacle takes a moment after it returns: wait for the file, then read it.

## XFCE on X11

The screen is `1280x800`. The top panel covers `y=0` to `y=27`, and the bottom panel covers `x=487` to `x=793` from `y=751` down. Place windows between `y=27` and `y=750`.

### Find, focus, move and close windows

`wmctrl`, `xdotool`, `xwininfo -id` and `maim -i` accept hex or decimal window ids.

```bash
wmctrl -lpGx
```

lists each window's id, workspace, pid, geometry, class and title. Launch an app and wait for its window:

```bash
nohup kitty >/dev/null 2>&1 &
APP_PID=$!
for i in {1..30}; do
	WIN_ID=$(xdotool search --onlyvisible --pid "$APP_PID" 2>/dev/null | head -n1)
	[ -n "$WIN_ID" ] && break
	sleep 0.1
done
```

Then:

```bash
xdotool windowactivate --sync "$WIN_ID"
wmctrl -ir "$WIN_ID" -e 0,80,60,800,500
xwininfo -id "$WIN_ID"
wmctrl -ic "$WIN_ID"
```

focus it, move and resize it, read its geometry and map state, and close it through the window manager.

### Press keys and click

```bash
xdotool getmouselocation --shell
xdotool mousemove --sync 300 250 click 1
xdotool mousemove --sync 300 250 mousedown 1 mousemove --sync 500 250 mouseup 1
xdotool type --delay 20 "echo 'hello world'"
xdotool key Return
xdotool key ctrl+shift+enter
```

Button `1` is left, `2` middle, `3` right, `4` scroll up, `5` scroll down. Focus your window first: keys go to whatever has the focus.

### Take a screenshot

`maim` draws the pointer by default. Leave out `-u` when you need to check where the pointer is.

```bash
maim /tmp/computer-use/desktop.png
maim -i "$WIN_ID" /tmp/computer-use/window.png
maim -g 800x500+80+60 /tmp/computer-use/region.png
```

## Drive a TUI in kitty

Remote control is off in `~/.config/kitty/kitty.conf`, so turn it on at launch with a unique socket:

```bash
SOCK=/tmp/computer-use/kitty-$(date +%s)-$$.sock
nohup kitty -o allow_remote_control=yes --listen-on "unix:$SOCK" >/dev/null 2>&1 &
kitten @ --to "unix:$SOCK" ls
kitten @ --to "unix:$SOCK" send-text "ls -la\r"
kitten @ --to "unix:$SOCK" get-text
```

A launch that returns 0 proves nothing about the socket: `ls` through it does. The config also matters on XFCE:

- `initial_window_width 120c` and `initial_window_height 40c` open kitty at `1227x1067`, past the bottom of the screen. Resize it after launch.
- `hide_window_decorations yes` removes the titlebar. Move kitty with `wmctrl -ir`, not by dragging.

## Hear what a window plays

You cannot hear it, so measure it. Record the sink's monitor, which is what actually reaches the sink, before the sink's own volume. It holds every app's sound, so first check that only yours is playing:

```bash
timeout 4 pw-record -P '{ stream.capture.sink=true }' --target <sink-node-name> --rate 48000 --channels 2 --format s16 /tmp/computer-use/out.wav
```

Prove the monitor reads with a quiet control tone from `pw-play`. Recording a stream's node directly misleads: it read sound from a stream the speakers never got. A stream in `running` state and moving bars do not prove sound.
