from pathlib import Path

PLAN = """Seven desk breaks | One a day, no gear. Stop if anything feels uncomfortable.
1. After your first email: Look at something across the room for 20 seconds; blink naturally.
2. Before your first call: Let your shoulders drop and breathe gently for 45 seconds, without holding your breath.
3. After a meeting: Roll your shoulders slowly backward 4 times, then forward 4 times (30 seconds).
4. Before lunch: Walk at an easy pace or gently lift and lower your heels while seated for 60 seconds.
5. After a typing block: Reach both hands forward, elbows soft, just to a light stretch. Hold 8 seconds, release, then repeat once (30 seconds total).
6. After reading a report: With feet flat, gently rock forward and back on your seat 5 times, then settle where sitting feels easy (30 seconds).
7. Before signing off: Look away from the screen for 20 seconds, then stand or change your seated position and breathe easily for 30 seconds."""


def main():
    if not 1 <= len(PLAN) <= 1000 or len(PLAN.splitlines()) != 8:
        raise ValueError('Expected a short introduction and seven daily breaks.')
    output = Path('/output/entry.txt')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(PLAN.encode('utf-8'))


if __name__ == '__main__':
    main()
