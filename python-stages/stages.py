"""
Three-stage program:
  Stage 1: Print "hello world"
  Stage 2: Print "stage 2"
  Stage 3: Run an infinite loop printing "infinite"
"""

import time


def stage_1():
    print("hello world")


def stage_2():
    print("stage 2")


def stage_3():
    while True:
        print("infinite")
        time.sleep(1)


if __name__ == "__main__":
    stage_1()
    stage_2()
    stage_3()
