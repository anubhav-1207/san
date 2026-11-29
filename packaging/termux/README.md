# San for Termux

This is **not** an APK. It is a Termux package containing a pure-Python
interpreter, so it works on every Termux architecture (aarch64, arm, x86_64).

## Requirements

```sh
pkg install python
```

## Install

Extract the archive and run the installer:

```sh
tar -xzf san-termux-all-arch.tar.gz
./install.sh
```

The installer copies `san` and `san.pyz` to `$PREFIX/bin`.

## Run

```sh
san path/to/program.san
san path/to/program.san explicit   # dump tokens and the AST
```

You can also run it without installing:

```sh
sh ./san path/to/program.san
```
