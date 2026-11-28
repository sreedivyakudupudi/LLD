# ZipReel Movie Content Management System

A high-performance movie content management system with multi-level caching for efficient search operations on streaming platforms.

## Features

- **Multi-level Caching System**
  - L1 Cache: User-specific recent searches (max 5 entries per user, LRU eviction)
  - L2 Cache: Global popular searches (max 20 entries, LFU eviction)
  - Primary Store: Complete movie database in memory

- **Comprehensive Search Capabilities**
  - Search by title
  - Search by genre
  - Search by release year
  - Multi-filter search (genre + year + minimum rating)

- **User Management**
  - User registration with preferred genres
  - User-specific search history caching

- **Performance Monitoring**
  - Cache hit/miss statistics
  - Search performance tracking
  - Cache level-wise analytics

## System Architecture

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   L1 Cache  │───▶│   L2 Cache  │───▶│Primary Store│
│ (User LRU)  │    │ (Global LFU)│    │ (All Data)  │
│ Max: 5/user │    │ Max: 20     │    │ In-Memory   │
└─────────────┘    └─────────────┘    └─────────────┘
```

## Quick Start

### Compilation
```bash
javac *.java
```

### Running the System
```bash
# Run with sample data and interactive mode
java ZipReelDriver

# Run unit tests
java ZipReelSystemTest
```

## Commands

### Movie Management
```
ADD_MOVIE <id> <title> <genre> <year> <rating>
```
Example:
```
ADD_MOVIE 1 "Inception" "Sci-Fi" 2010 9.5
```

### User Management
```
ADD_USER <id> <name> <preferred_genre>
```
Example:
```
ADD_USER 1 "John" "Action"
```

### Search Operations
```
SEARCH <user_id> <search_type> <search_value>
```
Search types: `TITLE`, `GENRE`, `YEAR`

Example:
```
SEARCH 1 GENRE "Action"
```

### Multi-Filter Search
```
SEARCH_MULTI <user_id> <genre> <year> <min_rating>
```
Example:
```
SEARCH_MULTI 1 "Action" 2020 8.0
```

### Cache Management
```
VIEW_CACHE_STATS
CLEAR_CACHE <cache_level>
```
Cache levels: `L1`, `L2`, `PRIMARY`

## Sample Output

```
Command: ADD_MOVIE 1 "Inception" "Sci-Fi" 2010 9.5
Result: Movie 'Inception' added successfully
---
Command: ADD_USER 1 "John" "Action"
Result: User 'John' added successfully
---
Command: SEARCH 1 GENRE "Sci-Fi"
Result: {Inception} (Found in PRIMARY)
---
Command: VIEW_CACHE_STATS
Result: L1 Cache Hits: 0
L2 Cache Hits: 0
Primary Store Hits: 1
Total Searches: 1
---
```

## Core Components

### Data Models
- **Movie**: Represents movie entities with ID, title, genre, year, and rating
- **User**: Represents users with ID, name, and preferred genre
- **SearchResult**: Encapsulates search results with cache level information

### Caching System
- **L1Cache**: User-specific LRU cache with 5 entries per user
- **L2Cache**: Global LFU cache with 20 entries total
- **PrimaryStore**: In-memory database with indexed search capabilities

### Search Engine
- **ZipReelSystem**: Main orchestrator handling all operations
- **CommandProcessor**: Parses and executes user commands
- **CacheStats**: Tracks cache performance metrics

## Cache Eviction Policies

### L1 Cache (LRU - Least Recently Used)
- Evicts the least recently accessed entry when capacity is reached
- Maintains user-specific search history
- Maximum 5 entries per user

### L2 Cache (LFU - Least Frequently Used)
- Evicts the least frequently accessed entry when capacity is reached
- In case of tie, evicts the least recently used
- Maximum 20 entries globally

## Performance Features

- **Intelligent Caching**: Multi-level cache hierarchy for optimal performance
- **Indexed Search**: Primary store maintains multiple indexes for fast lookups
- **Cache Statistics**: Real-time monitoring of cache performance
- **Memory Efficient**: In-memory storage with configurable cache sizes

## Error Handling

The system includes comprehensive error handling for:
- Duplicate movie/user IDs
- Invalid search parameters
- Malformed commands
- Cache overflow scenarios
- Non-existent user searches

## Testing

Run the comprehensive test suite:
```bash
java ZipReelSystemTest
```

Tests cover:
- Data model validation
- Cache functionality
- Search operations
- Error handling
- Eviction policies

## Design Patterns

- **Strategy Pattern**: Different cache eviction strategies (LRU/LFU)
- **Command Pattern**: Command processing system
- **Observer Pattern**: Cache statistics tracking
- **Factory Pattern**: Movie and user creation

## Future Enhancements

- Persistent storage integration
- Advanced search algorithms
- Machine learning-based cache optimization
- REST API interface
- Real-time analytics dashboard

## License

This project is developed as a demonstration of multi-level caching systems for educational purposes.
