# San Programming Language

> **Go rewrite (`san-go` branch):** this branch tracks the Go implementation.
> Language functionality is not implemented yet; the repository contains the
> package skeleton and documentation. The language documentation below is the
> semantic reference from the original implementation. See
> [`internal/README.md`](internal/README.md) for the package map and
> [`cmd/README.md`](cmd/README.md) for executable entry points.

<div align="center">
  <img src="./file_00000000cc2c82078b0725f3aa2e6ec1.png" alt="Arc Logo" width="150" height="150" style="border-radius: 50%;">
</div>

<div align="center">

![LANGUAGE](https://img.shields.io/badge/Language-Python-blue)

![License](https://img.shields.io/badge/License-MIT-green)

![Lines of Code](https://img.shields.io/badge/Lines%20of%20Code-~2,424-red)

![Status](https://img.shields.io/badge/Status-In_Development-yellow)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)

</div>

---

San is a dynamically and strongly typed, dynamically-scoped programming language designed with simplicity and clarity in mind. It features a complete lexer, recursive descent parser, and tree-walking interpreter.
[Visit Website](https://san-web-pi.vercel.app/)
## Features

- **Variables**: Declare mutable (`dec`) and immutable (`const`) variables
- **Data Types**: Integers, floats, strings, booleans, null
- **Operators**: Arithmetic (`+`, `-`, `*`, `/`, `**`), comparison (`>`, `<`, `==`, `!=`, `>=`, `<=`), logical (`&&`, `||`, `!`)
- **Arrays**: Declare, index, and slice arrays and perform operations
- **Tuple**: Declare, index, slice and perform other operations
- **Indexing**: Access elements by index in a `string` or an `array`
- **Slicing**: Access elements within an origin and destination indices
- **Control Flow**: `if/elif/else` conditionals, `while` and `for` loops, `break` statements
- **Functions**: First-class function definitions with parameters, closures, and `return` values
- **I/O**: `stdout()` for printing, `scan(variable: type)` for user input
- **Scoping**: Proper dynamic scoping with environment chains
- **Standard Library**: Consisting of 50+ highly optimized in-built functions

### [Try out San in your browser](https://san-qftd.onrender.com)



## Installation

Clone the repository:

```bash
git clone https://github.com/anubhav-1207/san
```
Change your directory to san
```bash
cd san
```
Run `main.py`
```bash
python main.py <file.san>
```

### Prebuilt executables

The GitHub Actions workflows publish these artifacts:

- **Windows** — `san-windows-x86_64.zip`. Extract it and run `san.exe` from a
  terminal, or double-click it and enter the path to a `.san` file.
- **macOS** — `san-macos-arm64.tar.gz` or `san-macos-x86_64.tar.gz`. Extract
  it and run `./san file.san`. If macOS blocks the unsigned binary, run
  `xattr -d com.apple.quarantine san` once.
- **Termux** — `san-termux-all-arch.tar.gz`. This is **not an APK**. Extract
  it, run `sh install.sh`, then use `san file.san`. Python is required:
  `pkg install python`.

### To use the TUI code editor for San, use:
- Just the editor
```bash
python san-code/main.py
```

- Launch a file in the editor
```bash
python san-code/main.py filepath.san
```

# Language Guide 
## Variables 
```c
dec x = 0 //mutable variable
const PI = 3.14 //immutable variable
flux x = 1 //reassign variables
```

## Control Flow 
```c
if (x > 5) {
  stdout("x is greater than 5")
} else {
  stdout("x is 5 or less")
}

dec i = 0
while (i < 10) {
  if (i == 5) {
    break
  }
  flux i = i + 1
}

for i in iterrange(1,100){
  stdout(i)
}
```

## Functions 
```c
func add(a, b) {
  return a + b
}

dec result = add(5, 3)
stdout(result)
```

## I/O
```c
scan(name: int)      // Read user input
stdout("Hello, World") // Print to stdout
```

## Comments
```c
// this is a single line comment
/* this is a
multi line comment */
```

## Arrays
```c
dec x = [1,2,3,4] //declare a mutable array
name = x[0] //assign array element to a variable using indexing 
stdout(name)
stdout(y[0]) //direct printing of the element of array
```

## Tuples
```c
dec x = tup([1,2,3,4,5,6,7,8]) //first method (preferred)
const y = (1,2,3,4,5,6,7,8) //second method 
stdout(x[3])
stdout(y[3])
stdout(len(x))
stdout(len(y))
```

## Statement Termination 
The lexer completely ignores ';' so you can skip it or use it, even use as many as you like. This is to ensure people from languages like JAVA, C, C++, Rust can use ';' and people from languages like Python can skip the ';'. Semi-colons have no meaning in San.
```c
//all of the code below is valid San programs

stdout("Hello World"); 
stdout("Hello world")
stdout("Hello world");;;;;;;;
```

## Indexing and Slicing
```c
dec string = "Hello World!"
dec array = [1,2,3,4]

//String Indexing
string[0]
//String Slicing
string[::1]
string[1:2:1]

//Array Indexing
array[3]
//Array Slicing
array[::-1]
```

## Libraries
```c
use math
stdout(sin(1))
stdout(cos(2))
stdout("Many more functions!!!");
```



# Examples 
You can check the `/tests` directory for more examples, files with the prefix "inv" are just to test the security features and will emit errors.

A complete neural network, written from scratch with San arrays, loops and
functions, lives in [`examples/neural_network.san`](examples/neural_network.san).
It is a generic multi-layer perceptron that trains a `3 -> 4 -> 1` sigmoid
network on 3-bit parity with backpropagation and binary cross-entropy:

```bash
python main.py examples/neural_network.san
```

Change the `LAYERS` array at the top of the file to try another shape, such as
`[3, 6, 4, 1]`. The implementation is explained in
[`docs/neural-network.md`](docs/neural-network.md).

## CPU emulator

[`cpu/`](cpu/README.md) contains SAN-16, a 16-bit CPU emulator and assembler
toolchain written in San. It exercises memory, stacks, recursion, flags,
bitwise operations, strings and I/O. Start with:

```bash
cd cpu
python3 tools/sanasm.py programs/sieve.sasm --run
```

The architecture is described in
[`cpu/docs/architecture.md`](cpu/docs/architecture.md), the instruction set in
[`cpu/docs/ISA.md`](cpu/docs/ISA.md), and measured timings in
[`cpu/docs/benchmarks.md`](cpu/docs/benchmarks.md).

# Architecture 
San consists of the following core components: 
- **Lexer**: To generate tokens from the raw source code.
- **Parser**: To create meaningful hierarchy among the code and to enforce precedence (mathematical and logical)
- **Interpreter**: It uses the visitor pattern method to visit and execute nodes.

# Limitations
- No module system
- Single threaded execution
- No type system

# Strengths
San is a programming language that has a great potential to be someone's first language because when you're learning San, you are learning the conventions as well as structure and syntax of various other languages such as C, C++, Python, JavaScript. 

# Why I Made San
- Wanted to prove compiler development is possible on an android
- Curiosity & interest
- To surpass my mentors
- To learn about computers
- As a school project, because everyone else were making boring stuff like games, library management system, etc.

# Acknowledgements
A huge thanks to:
- People of `r/compilers` in reddit.
- To LLMs (ChatGPT, Gemini, Claude), though I didn't vibe-code it, but I learnt it with the help of AI because most of the tutorials were in Java or C, which I didn't know.
- My friend Aditya Vishal for resources, though he is not in programming field, but he provided me with much needed basic stuff when I did not have them.
- Of course, towards coffee. 
