#!/usr/bin/env python3
# Created By: Deepak
# Date: 12/29/2026
# This program calculates the volume of a square pyramid


def calculate_volume(base, height):
    volume = (base * base * height) / 3
    return volume


def main():
    base = float(input("Enter the base length: "))
    height = float(input("Enter the height: "))

    volume = calculate_volume(base, height)

    print("The volume of the square pyramid is:", volume)


if __name__ == "__main__":
    main()
