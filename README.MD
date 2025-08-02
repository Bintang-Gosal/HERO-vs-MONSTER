# Hero vs. Monster: A Composition-Based OOP Project

This project is a simple text-based game built to demonstrate Object-Oriented Programming (OOP) principles, primarily Composition.

# What I Learned

This game's design uses a "has-a" relationship (composition) instead of a traditional "is-a" relationship (inheritance).

- GameEntity has a Character for core data (health, attack power).

- GameEntity has a Hero or Monster for unique game logic (spells, special attacks).

This approach creates a more flexible and modular design, making the code easier to maintain and scale. I also used encapsulation with @property and @setter to protect data and handle validation consistently.

# Gameplay

The game features a turn-based combat loop with a simple command menu. You can perform a basic attack or cast a spell, while the monster automatically retaliates on its turn. The game ends when either character's health reaches zero.