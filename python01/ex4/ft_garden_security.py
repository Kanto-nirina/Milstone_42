#!/usr/bin/env python3
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_security.py                             :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: karatsar <karatsar@student.42antananari   +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/03/21 17:04:58 by karatsar        #+#    #+#               #
#  Updated: 2026/03/25 09:30:32 by karatsar        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class Plant:
    def __init__(self, name, height, age) -> None:
        self.name: str = name
        self.height: float = height
        self.plant_age: int = age

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.plant_age} days old")

    def set_height(self, new_height) -> None:
        if (self.height > new_height):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self.height = new_height

    def set_age(self, new_age) -> None:
        if (self.plant_age > new_age):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self.plant_age = new_age

    def get_height(self) -> float:
        return (self.height)

    def get_age(self) -> int:
        return (self.plant_age)


def ft_print(Plant):
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15, 10)
    print("Plant created: ", end="")
    rose.show()
    rose.set_height(25)
    rose.set_age(30)
    print(f"\nHeight updated: {rose.get_height()}cm")
    print(f"Age updated: {rose.get_age()} days\n")
    rose.set_height(10)
    rose.set_age(10)
    print("\nCurrent state: ", end="")
    rose.show()


if __name__ == "__main__":
    ft_print(Plant)
