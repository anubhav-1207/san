#!/system/bin/sh
set -eu

SELF=$0
case "$SELF" in
    */*) ;;
    *) SELF=$(command -v -- "$SELF" 2>/dev/null || echo "$SELF") ;;
esac
DIR=${SELF%/*}
PREFIX=${PREFIX:-/data/data/com.termux/files/usr}

if ! command -v python3 >/dev/null 2>&1; then
    echo "Python 3 is required. Install it with: pkg install python" >&2
    exit 1
fi

mkdir -p "$PREFIX/bin"
cp "$DIR/san" "$PREFIX/bin/san"
cp "$DIR/san.pyz" "$PREFIX/bin/san.pyz"
chmod 755 "$PREFIX/bin/san"
chmod 644 "$PREFIX/bin/san.pyz"

echo "Installed san to $PREFIX/bin/san"
echo "Run: san path/to/file.san"
