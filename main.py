import argparse
import sys

from lib.models import User
from lib.storage import load_users, save_users


def build_parser():
    parser = argparse.ArgumentParser(description="Manage user tasks.")
    parser.add_argument("--file", default="tasks.json", help="where tasks are saved")
    commands = parser.add_subparsers(dest="command", required=True)

    for name, help_text in [
        ("add-task", "add a task to a user"),
        ("complete-task", "mark a task as complete"),
    ]:
        command = commands.add_parser(name, help=help_text)
        command.add_argument("user")
        command.add_argument("title")

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    users = load_users(args.file)
    user = users.setdefault(args.user, User(args.user))

    try:
        if args.command == "add-task":
            user.add_task(args.title)
            message = f"Added '{args.title}' for {user.name}"
        else:
            user.complete_task(args.title)
            message = f"Completed '{args.title}' for {user.name}"
    except ValueError as error:
        print(f"Error: {error}")
        return 1

    save_users(args.file, users)
    print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
