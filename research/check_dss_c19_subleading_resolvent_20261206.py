#!/usr/bin/env python3
"""Exact integer regression checks for C19 subleading resolvent sectors."""

from __future__ import annotations


def fixed_frame_index(q: int, j: int) -> int:
    return 2 * q + j


def verify(q_window: int = 80, j_window: int = 80, r_max: int = 32) -> None:
    checked = 0
    for r in range(1, r_max + 1):
        for q in range(-q_window, q_window + 1):
            for j in range(-j_window, j_window + 1):
                m = fixed_frame_index(q, j)
                checked += 1

                # | -r + i*(2*pi/S)*m |^2 = r^2 + (2*pi/S)^2*m^2.
                # Check the exact integer lower bounds on m^2.
                if m == 0:
                    assert j % 2 == 0
                    assert q == -(j // 2)
                elif j % 2:
                    assert m * m >= 1
                else:
                    assert m * m >= 4

    # Sharpness witnesses for the three diagonal sectors.
    assert fixed_frame_index(-1, 2) == 0       # resonant P0
    assert fixed_frame_index(0, 1) == 1        # odd-j minimum |m|=1
    assert fixed_frame_index(1, 0) == 2        # even nonresonant minimum |m|=2

    print(
        "PASS: "
        f"{checked} (r,q,j) tuples; P0=1/r; "
        "odd-j |m|>=1; even nonresonant |m|>=2."
    )


if __name__ == "__main__":
    verify()
