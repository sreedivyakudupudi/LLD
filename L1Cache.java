import java.util.*;

/**
 * L1 Cache implementation using LRU (Least Recently Used) eviction policy
 * User-specific cache with maximum 5 entries per user
 */
public class L1Cache {
    private Map<Integer, LinkedHashMap<String, List<Movie>>> userCaches;
    private final int MAX_ENTRIES_PER_USER = 5;
    
    public L1Cache() {
        this.userCaches = new HashMap<>();
    }
    
    /**
     * Get movies from L1 cache for a specific user and search key
     */
    public List<Movie> get(int userId, String searchKey) {
        LinkedHashMap<String, List<Movie>> userCache = userCaches.get(userId);
        if (userCache == null) {
            return null;
        }
        
        List<Movie> result = userCache.get(searchKey);
        if (result != null) {
            // Move to end (most recently used)
            userCache.remove(searchKey);
            userCache.put(searchKey, result);
        }
        return result;
    }
    
    /**
     * Put movies into L1 cache for a specific user
     */
    public void put(int userId, String searchKey, List<Movie> movies) {
        userCaches.computeIfAbsent(userId, k -> new LinkedHashMap<String, List<Movie>>() {
            @Override
            protected boolean removeEldestEntry(Map.Entry<String, List<Movie> > eldest) {
                return size() > MAX_ENTRIES_PER_USER;
            }
        });
        
        LinkedHashMap<String, List<Movie>> userCache = userCaches.get(userId);
        userCache.put(searchKey, new ArrayList<>(movies));
    }
    
    /**
     * Check if a search key exists in L1 cache for a user
     */
    public boolean contains(int userId, String searchKey) {
        LinkedHashMap<String, List<Movie>> userCache = userCaches.get(userId);
        return userCache != null && userCache.containsKey(searchKey);
    }
    
    /**
     * Clear L1 cache for a specific user
     */
    public void clearUserCache(int userId) {
        userCaches.remove(userId);
    }
    
    /**
     * Clear all L1 caches
     */
    public void clearAll() {
        userCaches.clear();
    }
    
    /**
     * Get cache size for a specific user
     */
    public int getUserCacheSize(int userId) {
        LinkedHashMap<String, List<Movie>> userCache = userCaches.get(userId);
        return userCache != null ? userCache.size() : 0;
    }
    
    /**
     * Get total number of users with cached data
     */
    public int getTotalUsers() {
        return userCaches.size();
    }
}
