#!/usr/bin/env python3
import hiwonder
import time

"""
Deterministic test for arm height on YOUR JetMax.

Important: Based on your observation that
S2 = 900, S3 = 900 makes the arm bend BACK and DOWN
into the base, we now assume:

- LOWER S2/S3  → arm goes UP / AWAY from base
- HIGHER S2/S3 → arm goes DOWN / TOWARD base

So we start with relatively LOW values for S2 and S3
to keep the arm high and safe.
"""

# -------------------------------
# TEST POSE (YOU WILL TUNE THESE)
# -------------------------------
TEST_S1 = 500   # base rotation (neutral-ish)
TEST_S2 = 400   # main shoulder joint (start high)
TEST_S3 = 400   # elbow/reach joint   (start high)
TEST_PWM = 90   # suction angle

MOVE_TIME = 2000  # ms
PAUSE_TIME = 3    # seconds before move


def main():
    print("Deterministic SAFE HEIGHT test (low S2/S3 = up)")

    print(
        f"Moving to test pose:\n"
        f"  S1={TEST_S1}\n"
        f"  S2={TEST_S2}\n"
        f"  S3={TEST_S3}\n"
        f"  PWM={TEST_PWM}\n"
    )

    time.sleep(PAUSE_TIME)

    hiwonder.serial_servo.set_position(1, TEST_S1, MOVE_TIME)
    hiwonder.serial_servo.set_position(2, TEST_S2, MOVE_TIME)
    hiwonder.serial_servo.set_position(3, TEST_S3, MOVE_TIME)
    hiwonder.pwm_servo1.set_position(TEST_PWM, 1)

    time.sleep(MOVE_TIME / 1000.0)
    print("Movement complete. Check suction clearance relative to rack/base.")


if __name__ == "__main__":
    main()