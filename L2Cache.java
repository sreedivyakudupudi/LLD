import java.util.*;

/**
 * L2 Cache implementation using LFU (Least Frequently Used) eviction policy
 * Global popular searches cache with maximum 20 entries
 */
public class L2Cache {
    private Map<String, CacheEntry> cache;
    private final int MAX_ENTRIES = 20;
    
    public L2Cache() {
        this.cache = new HashMap<>();
    }
    
    /**
     * Cache entry with frequency tracking for LFU
     */
    private static class CacheEntry {
        List<Movie> movies;
        int frequency;
        long lastAccessTime;
        
        CacheEntry(List<Movie> movies) {
            this.movies = new ArrayList<>(movies);
            this.frequency = 1;
            this.lastAccessTime = System.currentTimeMillis();
        }
        
        void incrementFrequency() {
            this.frequency++;
            this.lastAccessTime = System.currentTimeMillis();
        }
    }
    
    /**
     * Get movies from L2 cache
     */
    public List<Movie> get(String searchKey) {
        CacheEntry entry = cache.get(searchKey);
        if (entry != null) {
            entry.incrementFrequency();
            return new ArrayList<>(entry.movies);
        }
        return null;
    }
    
    /**
     * Put movies into L2 cache
     */
    public void put(String searchKey, List<Movie> movies) {
        if (cache.size() >= MAX_ENTRIES && !cache.containsKey(searchKey)) {
            evictLeastFrequentlyUsed();
        }
        cache.put(searchKey, new CacheEntry(movies));
    }
    
    /**
     * Check if a search key exists in L2 cache
     */
    public boolean contains(String searchKey) {
        return cache.containsKey(searchKey);
    }
    
    /**
     * Evict the least frequently used entry
     * In case of tie, evict the least recently used
     */
    private void evictLeastFrequentlyUsed() {
        String keyToEvict = null;
        int minFrequency = Integer.MAX_VALUE;
        long oldestTime = Long.MAX_VALUE;
        
        for (Map.Entry<String, CacheEntry> entry : cache.entrySet()) {
            CacheEntry cacheEntry = entry.getValue();
            if (cacheEntry.frequency < minFrequency || 
                (cacheEntry.frequency == minFrequency && cacheEntry.lastAccessTime < oldestTime)) {
                minFrequency = cacheEntry.frequency;
                oldestTime = cacheEntry.lastAccessTime;
                keyToEvict = entry.getKey();
            }
        }
        
        if (keyToEvict != null) {
            cache.remove(keyToEvict);
        }
    }
    
    /**
     * Clear L2 cache
     */
    public void clear() {
        cache.clear();
    }
    
    /**
     * Get current cache size
     */
    public int size() {
        return cache.size();
    }
    
    /**
     * Get cache statistics
     */
    public Map<String, Integer> getFrequencyStats() {
        Map<String, Integer> stats = new HashMap<>();
        for (Map.Entry<String, CacheEntry> entry : cache.entrySet()) {
            stats.put(entry.getKey(), entry.getValue().frequency);
        }
        return stats;
    }
}
