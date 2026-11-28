import java.util.*;
import java.util.stream.Collectors;

/**
 * Main ZipReel movie content management system with multi-level caching
 */
public class ZipReelSystem {
    private Map<Integer, User> users;
    private PrimaryStore primaryStore;
    private L1Cache l1Cache;
    private L2Cache l2Cache;
    private CacheStats cacheStats;
    
    public ZipReelSystem() {
        this.users = new HashMap<>();
        this.primaryStore = new PrimaryStore();
        this.l1Cache = new L1Cache();
        this.l2Cache = new L2Cache();
        this.cacheStats = new CacheStats();
    }
    
    /**
     * Add a movie to the system
     */
    public String addMovie(int id, String title, String genre, int year, double rating) {
        try {
            Movie movie = new Movie(id, title, genre, year, rating);
            primaryStore.addMovie(movie);
            return "Movie '" + title + "' added successfully";
        } catch (IllegalArgumentException e) {
            return "Error: " + e.getMessage();
        }
    }
    
    /**
     * Add a user to the system
     */
    public String addUser(int id, String name, String preferredGenre) {
        try {
            if (users.containsKey(id)) {
                return "Error: User with ID " + id + " already exists";
            }
            User user = new User(id, name, preferredGenre);
            users.put(id, user);
            return "User '" + name + "' added successfully";
        } catch (Exception e) {
            return "Error: " + e.getMessage();
        }
    }
    
    /**
     * Search movies by various criteria
     */
    public SearchResult search(int userId, String searchType, String searchValue) {
        if (!users.containsKey(userId)) {
            return new SearchResult(new ArrayList<>(), "ERROR", cacheStats.getTotalSearches());
        }
        
        String searchKey = searchType + ":" + searchValue;
        List<Movie> results = new ArrayList<>();
        String cacheLevel = "PRIMARY";
        
        // Check L1 cache first
        if (l1Cache.contains(userId, searchKey)) {
            results = l1Cache.get(userId, searchKey);
            cacheLevel = "L1";
            cacheStats.recordCacheHit("L1");
        }
        // Check L2 cache
        else if (l2Cache.contains(searchKey)) {
            results = l2Cache.get(searchKey);
            cacheLevel = "L2";
            cacheStats.recordCacheHit("L2");
            // Update L1 cache
            l1Cache.put(userId, searchKey, results);
        }
        // Search in primary store
        else {
            results = performSearch(searchType, searchValue);
            cacheLevel = "PRIMARY";
            cacheStats.recordCacheHit("PRIMARY");
            
            // Update both caches
            l1Cache.put(userId, searchKey, results);
            l2Cache.put(searchKey, results);
        }
        
        return new SearchResult(results, cacheLevel, cacheStats.getTotalSearches());
    }
    
    /**
     * Multi-filter search
     */
    public SearchResult searchMulti(int userId, String genre, int year, double minRating) {
        if (!users.containsKey(userId)) {
            return new SearchResult(new ArrayList<>(), "ERROR", cacheStats.getTotalSearches());
        }
        
        String searchKey = "MULTI:" + genre + ":" + year + ":" + minRating;
        List<Movie> results = new ArrayList<>();
        String cacheLevel = "PRIMARY";
        
        // Check L1 cache first
        if (l1Cache.contains(userId, searchKey)) {
            results = l1Cache.get(userId, searchKey);
            cacheLevel = "L1";
            cacheStats.recordCacheHit("L1");
        }
        // Check L2 cache
        else if (l2Cache.contains(searchKey)) {
            results = l2Cache.get(searchKey);
            cacheLevel = "L2";
            cacheStats.recordCacheHit("L2");
            // Update L1 cache
            l1Cache.put(userId, searchKey, results);
        }
        // Search in primary store
        else {
            results = primaryStore.searchMultiFilter(genre, year, minRating);
            cacheLevel = "PRIMARY";
            cacheStats.recordCacheHit("PRIMARY");
            
            // Update both caches
            l1Cache.put(userId, searchKey, results);
            l2Cache.put(searchKey, results);
        }
        
        return new SearchResult(results, cacheLevel, cacheStats.getTotalSearches());
    }
    
    /**
     * Perform search in primary store based on search type
     */
    private List<Movie> performSearch(String searchType, String searchValue) {
        switch (searchType.toUpperCase()) {
            case "TITLE":
                return primaryStore.searchByTitle(searchValue);
            case "GENRE":
                return primaryStore.searchByGenre(searchValue);
            case "YEAR":
                try {
                    int year = Integer.parseInt(searchValue);
                    return primaryStore.searchByYear(year);
                } catch (NumberFormatException e) {
                    return new ArrayList<>();
                }
            default:
                return new ArrayList<>();
        }
    }
    
    /**
     * View cache statistics
     */
    public String viewCacheStats() {
        return cacheStats.toString();
    }
    
    /**
     * Clear specific cache level
     */
    public String clearCache(String cacheLevel) {
        switch (cacheLevel.toUpperCase()) {
            case "L1":
                l1Cache.clearAll();
                return "L1 cache cleared successfully";
            case "L2":
                l2Cache.clear();
                return "L2 cache cleared successfully";
            case "PRIMARY":
                // Note: In a real system, you might not want to clear primary store
                return "Primary store cannot be cleared";
            default:
                return "Invalid cache level. Use L1, L2, or PRIMARY";
        }
    }
    
    /**
     * Get user by ID
     */
    public User getUser(int userId) {
        return users.get(userId);
    }
    
    /**
     * Get all users
     */
    public Collection<User> getAllUsers() {
        return users.values();
    }
    
    /**
     * Get total number of users
     */
    public int getTotalUsers() {
        return users.size();
    }
    
    /**
     * Get total number of movies
     */
    public int getTotalMovies() {
        return primaryStore.getTotalMovies();
    }
}
