import sys


def add_task(tasks, title):
    tasks.append(title)


if __name__ == "__main__":
    tasks = []
    for title in sys.argv[1:]:
        add_task(tasks, title)
    for title in tasks:
        print(f"- {title}")
