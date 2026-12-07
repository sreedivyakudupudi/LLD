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

## Type	          Purpose	                                              Example
Virtual Proxy	    Delays expensive object creation	                    Lazy image loading
Protection Proxy	Controls access based on permissions	                Admin-only access
Remote Proxy	    Represents an object in another process or machine	  API client
Caching Proxy	    Caches results to avoid repeated operations	          Database query caching
Logging Proxy	    Records access and operations	                        API request logging
