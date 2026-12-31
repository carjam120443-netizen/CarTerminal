# CarTerminal

CarTerminal is a custom GTK4 terminal emulator powered by the VTE 3.91 GTK4 widget.

## Features in v0.1.0

- Native GTK4 application window
- Real shell sessions powered by VTE
- Shell selection using the user's `$SHELL`, with Bash/sh fallback
- Multiple terminal tabs
- Copy and paste controls
- Keyboard shortcuts
- Custom dark color palette
- Debian package build script
- GitHub Actions builds and publishes Debian packages

## Requirements

- Ubuntu or Debian with GTK 4 and VTE's GTK4 introspection package
- Python 3 and PyGObject
- A graphical desktop session (Wayland or X11)

## Install dependencies

```bash
sudo apt update
sudo apt install python3 python3-gi gir1.2-gtk-4.0 gir1.2-vte-3.91
```

The package name for VTE's GTK4 introspection bindings can vary by distribution release. If `gir1.2-vte-3.91` is unavailable, check whether your release provides the GTK4 VTE typelib. Do not substitute `gir1.2-vte-2.91`: that is the GTK3 API and is not compatible with this GTK4 application.

## Run from source

From the repository root:

```bash
python3 -m carterminal
```

## Build a Debian package locally

```bash
chmod +x packaging/build-deb.sh
./packaging/build-deb.sh
sudo apt install ./build/carterminal_0.1.0_all.deb
```

Launch from the applications menu or run:

```bash
carterminal
```

## Automated GitHub Actions builds

The `.github/workflows/build-deb.yml` workflow automatically builds the `.deb` package when code is pushed to `main`, when a pull request targets `main`, or when manually started from the Actions tab.

- Every successful build uploads the Debian package as a workflow artifact.
- Artifacts are retained for 30 days.
- Pushing a version tag beginning with `v` also creates a GitHub Release and attaches the built `.deb` file.

To publish the current version as a release, push its tag:

```bash
git tag v0.1.0
git push origin v0.1.0
```

The package version in `packaging/build-deb.sh` must match the release tag. For example, `v0.1.0` corresponds to `carterminal_0.1.0_all.deb`.

To download a build without making a release, open the repository's **Actions** tab, select a successful **Build Debian package** run, and download its artifact.

## Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| Ctrl+Shift+T | New tab |
| Ctrl+Shift+W | Close current tab |
| Ctrl+Shift+C | Copy selected text |
| Ctrl+Shift+V | Paste |

## Configuration

User configuration is stored at `~/.config/carterminal/config.json`. The initial version creates this file location and uses built-in defaults; a graphical settings editor is planned for a later release.

## License

MIT. See [LICENSE](LICENSE).
