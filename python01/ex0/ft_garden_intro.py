#!/usr/bin/env python3
# ************************************************************************* #
#                                                                           #
#                                                      :::      ::::::::    #
#  ft_garden_intro.py                                :+:      :+:    :+:    #
#                                                  +:+ +:+         +:+      #
#  By: karatsar <karatsar@student.42antananari   +#+  +:+       +#+         #
#                                              +#+#+#+#+#+   +#+            #
#  Created: 2026/03/21 14:35:16 by karatsar        #+#    #+#               #
#  Updated: 2026/03/25 07:42:26 by karatsar        ###   ########.fr        #
#                                                                           #
# ************************************************************************* #


def ft_garden_intro() -> None:
    name: str = "Rose"
    height: float = 25
    age: int = 30
    print("=== Welcome to My Garden ===")
    print(f"Plant: {name}\nHeight: {height}cm\nAge: {age} days\n")
    print("=== End of Program ===")


if __name__ == "__main__":
    ft_garden_intro()
