# Surayegin Aleksandr
def print_green(text, **kwargs):
    print(f"\033[32m{text}\033[0m", **kwargs)


def print_red(text, **kwargs):
    print(f"\033[31m{text}\033[0m", **kwargs)


def print_blue(text, **kwargs):
    print(f"\033[36m{text}\033[0m", **kwargs)


def print_yellow(text, **kwargs):
    print(f"\033[33m{text}\033[0m", **kwargs)