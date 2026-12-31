#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PKG="carterminal_0.1.0_all"
BUILD="$ROOT/build/$PKG"

rm -rf "$BUILD"
mkdir -p "$BUILD/DEBIAN" \
         "$BUILD/usr/lib/carterminal/carterminal" \
         "$BUILD/usr/bin" \
         "$BUILD/usr/share/applications" \
         "$BUILD/usr/share/icons/hicolor/scalable/apps"

cat > "$BUILD/DEBIAN/control" <<'EOF'
Package: carterminal
Version: 0.1.0
Section: utils
Priority: optional
Architecture: all
Depends: python3, python3-gi, gir1.2-gtk-4.0, gir1.2-vte-3.91
Maintainer: CarTerminal contributors
Description: Custom GTK4 and VTE terminal emulator
 A lightweight terminal emulator with tabs and a custom dark interface.
EOF

cp -r "$ROOT/carterminal/." "$BUILD/usr/lib/carterminal/carterminal/"

cat > "$BUILD/usr/bin/carterminal" <<'EOF'
#!/usr/bin/python3
import sys
sys.path.insert(0, "/usr/lib/carterminal")
from carterminal.app import main
main()
EOF

chmod 0755 "$BUILD/usr/bin/carterminal"
install -m 0644 "$ROOT/data/carterminal.desktop" "$BUILD/usr/share/applications/carterminal.desktop"
install -m 0644 "$ROOT/data/carterminal.svg" "$BUILD/usr/share/icons/hicolor/scalable/apps/carterminal.svg"

dpkg-deb --build "$BUILD" "$ROOT/build/carterminal_0.1.0_all.deb"
echo "Built: $ROOT/build/carterminal_0.1.0_all.deb"
