#main.py
#------------------------------------------------------------------------
# This is the entry point for San. 
# All programmes start from here 
#------------------------------------------------------------------------

# ---Importing Dependencies---------------------------------------------
import sys
from colorama import Fore, init
from src.parser import *
from src.interpreter import *

# Avoid UnicodeEncodeError on legacy Windows terminals and redirected output.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(errors="replace")
        except Exception:
            pass

#---Setup autoreset to white color--------------------------------------
init(autoreset = True)
#-----------------------------------------------------------------------

SAN_VERSION = "1.4.4"
USAGE = "Usage: san <file.san> [explicit]\n"

#---File Runner Function-----------------------------------------------
def run_file(filename,pipeline_flags= False):
    """
    Reads the terminal input and runs the file.
    Returns 0 on success and 1 on failure.
    """
    if not filename.lower().endswith('.san'):
        print(Fore.RED + "Error: File must have .san extension")
        return 1

    try:
        with open(filename, 'r', encoding='utf-8') as f:
            source = f.read()
    except FileNotFoundError:
        print(Fore.RED+f"Error: File '{filename}' not found")
        return 1
    except UnicodeDecodeError:
        print(Fore.RED+f"Error: File '{filename}' is not valid UTF-8")
        return 1
    except OSError as error:
        print(Fore.RED+f"Error: Could not read '{filename}': {error}")
        return 1
    
    try:
        if pipeline_flags: # when user wants to read the tokens and ASTs
            if pipeline_flags == 'explicit':
                lexer = Lexer(source)
                tokens = lexer.tokenise()
                
                print(Fore.RED+"\n====================================================")
                print(Fore.CYAN + "\n[!]" + Fore.GREEN+" Initialising Lexer")
                print(Fore.CYAN + "\t[-]" + Fore.GREEN+" Tokenization Finished")
                
                for tok in tokens:
                    print(Fore.LIGHTMAGENTA_EX + "\t\t[+]" + Fore.BLUE+f"{tok}")

                parser = Parser(tokens)
                
                print(Fore.CYAN + "\n\t[-]" + Fore.GREEN+" Passed tokens")
                
                print(Fore.RED+"\n====================================================")
                ast = parser.parse()
                
                print(Fore.CYAN + "\n[!]" + Fore.GREEN+" Initialising Parser")
                print(Fore.CYAN + "\t[-]" + Fore.GREEN+" Finished parsing")
                print(Fore.LIGHTMAGENTA_EX + "\n[+]" + Fore.BLUE+f'{ast}')
                print(Fore.RED+"\n====================================================")
                
                print(Fore.RED+"\n====================================================")
                evaluator = Evaluator()
                print(Fore.CYAN + "\n\t[-]" + Fore.GREEN+" Received AST")
                print(Fore.CYAN + "\t[-]" + Fore.GREEN+" Evaluated AST")
                print(Fore.RED+"\n====================================================")
                
                print(Fore.BLUE+"\n=====================OUTPUT=========================")
                print(Fore.CYAN + "[-]" + Fore.GREEN+" Evaluating")
                evaluator.evaluate(ast)

        else: # running without the 'explicit' tag
            lexer = Lexer(source)
            tokens = lexer.tokenise()
            parser = Parser(tokens)
            ast = parser.parse()
            evaluator = Evaluator()
            evaluator.evaluate(ast)

    except (InvalidTokenError, UnterminatedStringLiteral, InvalidIdentifier, InvalidFloatLiteral, UnintialisedStringLiteral,UnexpectedTokenError,ControlFLowError, NullFuncBody,AccidentalReassError,UndefinedVariable,ConstantMutation,UndefinedFunc,ZeroDivisionError,ConstantArrayError,InsufficientFuncArgs,InvalidLibraryImported,InvalidTypeConv,MalformedTupleError,MalformedTypeOperation,OutOfBoundsError) as e:
        print(Fore.RED+f"{e.__class__.__name__}: {e}")
        return 1

    return 0

#---Running The File------------------------------------------------------------------
def _prompt_for_file():
    print(f"San {SAN_VERSION}")
    print("Enter the path to a .san file (or press Enter to quit): ", end="", flush=True)
    try:
        path = input().strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return None

    # Windows adds quotes when a file is dragged into a console.
    if len(path) >= 2 and path[0] == path[-1] and path[0] in "\"'":
        path = path[1:-1].strip()
    return path or None


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    prompted = False

    if not args:
        if not sys.stdin.isatty():
            print(USAGE, end="", file=sys.stderr)
            return 2

        path = _prompt_for_file()
        if path is None:
            print("No file given.", file=sys.stderr)
            return 2
        args = [path]
        prompted = True

    if args[0] in ("-h", "--help"):
        print(USAGE, end="")
        return 0
    if args[0] in ("-v", "--version"):
        print(f"san {SAN_VERSION}")
        return 0

    if len(args) > 2:
        print(USAGE, end="", file=sys.stderr)
        return 2

    pipeline_flags = args[1] if len(args) == 2 else False
    if pipeline_flags and pipeline_flags != "explicit":
        print(f"Error: unknown option '{pipeline_flags}'", file=sys.stderr)
        print(USAGE, end="", file=sys.stderr)
        return 2

    status = run_file(args[0], pipeline_flags)

    # Keep the console open when the executable was started by
    # double-clicking it, so the output stays readable.
    if prompted:
        try:
            input("\nPress Enter to exit...")
        except (EOFError, KeyboardInterrupt):
            print()

    return status


if __name__ == "__main__":
    sys.exit(main())
