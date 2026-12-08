# [RPG Character Creation System ](https://github.com/sreedivyakudupudi/LLD/tree/parking/RolePlayingGame)

A Python-based RPG Character Creation System demonstrating object-oriented programming and design patterns, particularly the **Builder** and **Prototype** patterns.

### Features
- Create different character types: Warrior, Mage, and Archer.
- Use the Builder Pattern to construct characters.
- Use the Prototype Pattern to clone predefined character templates.
- Maintain a Character Registry to manage prototypes.
- Manage characters through a Character Manager.
- Implement inventory management with support for adding, removing, updating, and viewing items.
- Ensure cloned characters have unique IDs and independent weapons, skills, and inventories.
- Include input validation and error handling.

### Technologies
- Python
- Object-Oriented Programming
- Builder Design Pattern
- Prototype Design Pattern

# [Media Player ]([(https://github.com/sreedivyakudupudi/LLD/tree/parking/Adapter_mp3)])
A Python-based Media Player Application demonstrating object-oriented programming and the **Adapter Design Pattern**.

### Features

- Support multiple media formats: MP4, VLC, and AVI.
- Define a common `MediaPlayer` interface for media playback operations.
- Use the Adapter Pattern to integrate incompatible media player interfaces.
- Implement separate adapters: `Mp4Adapter`, `VLCAdapter`, and `AviAdapter`.
- Support common playback operations: play, pause, and stop.
- Use composition to wrap existing media player objects.
- Keep the client (`AudioPlayer`) independent of concrete media player implementations.
- Allow new media formats to be integrated without modifying existing client code.
- Demonstrate loose coupling, polymorphism, and the Open/Closed Principle.

### Technologies

- Python
- Object-Oriented Programming (OOP)
- Adapter Design Pattern
- Abstraction and Polymorphism
- Composition over Inheritance

## Proxy Pattern
The Proxy Pattern is a structural design pattern that provides a substitute or placeholder object for another object to control access to it.

<img width="857" height="271" alt="image" src="https://github.com/user-attachments/assets/18c5b582-38ac-4632-8450-9c84a12951cd" />

<img width="655" height="166" alt="image" src="https://github.com/user-attachments/assets/225baf84-0bcd-4ca5-91d9-80e189023fc4" />

## Iterator Pattern
The Iterator Pattern is used to traverse elements of a collection without exposing its internal implementation. Without it, clients may need to know how the collection is stored and implement traversal logic themselves, leading to tight coupling and duplicated code. By introducing an iterator, we separate traversal logic from the collection, improve encapsulation, and support multiple traversal strategies like forward and reverse iteration

## Template Method Pattern
The Template Method pattern defines the skeleton of an algorithm in a method, deferring some steps to subclasses. It allows you to keep the overall structure of the process consistent, while giving subclasses the flexibility to customize specific parts of the algorithm.


