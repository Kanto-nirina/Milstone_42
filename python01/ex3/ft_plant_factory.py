#!/usr/bin/env python3
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_plant_factory.py                               :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: karatsar <karatsar@student.42antananari   +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/03/21 16:14:29 by karatsar        #+#    #+#               #
#  Updated: 2026/03/25 08:13:50 by karatsar        ###   ########.fr        #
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
    print("=== Plant Factory Output ===")
    creat = [Plant("Rose", 25, 30), Plant("Oak", 200, 365),
             Plant("Cactus", 5, 90), Plant("Sunflower", 80, 45),
             Plant("Fern", 15, 120)]
    for created in creat:
        print("created: ", end="")
        created.show()


if __name__ == "__main__":
    ft_print(Plant)
