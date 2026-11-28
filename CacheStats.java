/**
 * Cache statistics tracking for monitoring cache performance
 */
public class CacheStats {
    private int l1CacheHits;
    private int l2CacheHits;
    private int primaryStoreHits;
    private int totalSearches;
    
    public CacheStats() {
        this.l1CacheHits = 0;
        this.l2CacheHits = 0;
        this.primaryStoreHits = 0;
        this.totalSearches = 0;
    }
    
    /**
     * Record a cache hit
     */
    public void recordCacheHit(String cacheLevel) {
        totalSearches++;
        switch (cacheLevel.toUpperCase()) {
            case "L1":
                l1CacheHits++;
                break;
            case "L2":
                l2CacheHits++;
                break;
            case "PRIMARY":
                primaryStoreHits++;
                break;
        }
    }
    
    /**
     * Record a cache miss (searches that don't find results)
     */
    public void recordCacheMiss() {
        totalSearches++;
    }
    
    // Getters
    public int getL1CacheHits() { return l1CacheHits; }
    public int getL2CacheHits() { return l2CacheHits; }
    public int getPrimaryStoreHits() { return primaryStoreHits; }
    public int getTotalSearches() { return totalSearches; }
    
    /**
     * Get cache hit ratio for L1 cache
     */
    public double getL1HitRatio() {
        return totalSearches > 0 ? (double) l1CacheHits / totalSearches : 0.0;
    }
    
    /**
     * Get cache hit ratio for L2 cache
     */
    public double getL2HitRatio() {
        return totalSearches > 0 ? (double) l2CacheHits / totalSearches : 0.0;
    }
    
    /**
     * Get cache hit ratio for Primary Store
     */
    public double getPrimaryStoreHitRatio() {
        return totalSearches > 0 ? (double) primaryStoreHits / totalSearches : 0.0;
    }
    
    /**
     * Get overall cache hit ratio
     */
    public double getOverallHitRatio() {
        return totalSearches > 0 ? (double) (l1CacheHits + l2CacheHits + primaryStoreHits) / totalSearches : 0.0;
    }
    
    /**
     * Reset all statistics
     */
    public void reset() {
        l1CacheHits = 0;
        l2CacheHits = 0;
        primaryStoreHits = 0;
        totalSearches = 0;
    }
    
    @Override
    public String toString() {
        return String.format(
            "L1 Cache Hits: %d\n" +
            "L2 Cache Hits: %d\n" +
            "Primary Store Hits: %d\n" +
            "Total Searches: %d",
            l1CacheHits, l2CacheHits, primaryStoreHits, totalSearches
        );
    }
}
