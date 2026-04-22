#!/usr/bin/env python3
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plant_growth.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: karatsar <karatsar@student.42antananari   +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/03/21 15:54:51 by karatsar        #+#    #+#               #
#  Updated: 2026/03/25 08:06:14 by karatsar        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


class Plant:
    def __init__(self, name, height, age) -> None:
        self.name: str = name
        self.height: float = height
        self.plant_age: int = age

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.plant_age} days old")

    def grow(self) -> None:
        self.height += 0.8

    def age(self) -> None:
        self.plant_age += 1


def ft_print(Plant) -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25, 30)
    i: int = 1
    while (i <= 7):
        print(f"=== Day {i} ===")
        rose.show()
        rose.grow()
        rose.age()
        i += 1


if __name__ == "__main__":
    ft_print(Plant)
