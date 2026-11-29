import sys

from sincedpy.commands import CommandHandler
from sincedpy.database import get_db_handler


def main() -> None:
    params = sys.argv[1:]
    db_handler = get_db_handler()

    with CommandHandler(db_handler) as cmd_handler:
        cmd_handler.run(*params)


if __name__ == "__main__":
    main()
