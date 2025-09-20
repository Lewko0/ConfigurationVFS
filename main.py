import shlex
import sys

VFS_NAME = "ConfigurVFS"

current_dir = "/"


def cmd_ls(args):
    print("ls called with args:", args)

def cmd_cd(args):
    global current_dir
    if not args:
        print("cd called with no args (would go to root)")
        current_dir = "/"
    else:
        print("cd called with args:", args)
        path = args[0]
        if path.startswith("/"):
            current_dir = path
        else:
            if current_dir.endswith("/"):
                current_dir = current_dir + path
            else:
                current_dir = current_dir + "/" + path
        if not current_dir.startswith("/"):
            current_dir = "/" + current_dir
    if not current_dir.endswith("/"):
        current_dir += "/"
    print(f"Current dir set to: {current_dir}")

def cmd_exit(args):
    print("Exiting shell...")
    sys.exit(0)

commands = {
    "ls": cmd_ls,
    "cd": cmd_cd,
    "exit": cmd_exit
}

def run_command_line(line):
    try:
        parts = shlex.split(line)
        if not parts:
            return
        cmd, *args = parts
        if cmd in commands:
            commands[cmd](args)
        else:
            print(f"Command not found: {cmd}")
    except Exception as e:
        print(f"Error: {e}")

def repl():
    print("Configur — Step 1")
    print("Commands: ls, cd, exit")
    while True:
        try:
            line = input(f"{VFS_NAME}:{current_dir}$ ")
        except EOFError:
            print()
            break
        except KeyboardInterrupt:
            print()
            continue
        run_command_line(line)

if __name__ == "__main__":
    repl()
