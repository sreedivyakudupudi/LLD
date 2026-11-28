import java.util.*;

/**
 * Unit tests for ZipReel system components
 */
public class ZipReelSystemTest {
    
    public static void main(String[] args) {
        System.out.println("=== Running ZipReel System Tests ===\n");
        
        testMovieCreation();
        testUserCreation();
        testL1Cache();
        testL2Cache();
        testPrimaryStore();
        testSearchFunctionality();
        testCacheEviction();
        testErrorHandling();
        
        System.out.println("=== All Tests Completed ===");
    }
    
    /**
     * Test movie creation and validation
     */
    public static void testMovieCreation() {
        System.out.println("Testing Movie Creation...");
        
        try {
            Movie movie = new Movie(1, "Test Movie", "Action", 2020, 8.5);
            assert movie.getId() == 1;
            assert movie.getTitle().equals("Test Movie");
            assert movie.getGenre().equals("Action");
            assert movie.getReleaseYear() == 2020;
            assert movie.getRating() == 8.5;
            
            System.out.println("✓ Movie creation test passed");
        } catch (Exception e) {
            System.out.println("✗ Movie creation test failed: " + e.getMessage());
        }
    }
    
    /**
     * Test user creation and validation
     */
    public static void testUserCreation() {
        System.out.println("Testing User Creation...");
        
        try {
            User user = new User(1, "Test User", "Action");
            assert user.getId() == 1;
            assert user.getName().equals("Test User");
            assert user.getPreferredGenre().equals("Action");
            
            System.out.println("✓ User creation test passed");
        } catch (Exception e) {
            System.out.println("✗ User creation test failed: " + e.getMessage());
        }
    }
    
    /**
     * Test L1 cache functionality
     */
    public static void testL1Cache() {
        System.out.println("Testing L1 Cache...");
        
        try {
            L1Cache cache = new L1Cache();
            List<Movie> movies = Arrays.asList(
                new Movie(1, "Movie 1", "Action", 2020, 8.5),
                new Movie(2, "Movie 2", "Comedy", 2021, 7.5)
            );
            
            // Test put and get
            cache.put(1, "test_key", movies);
            List<Movie> retrieved = cache.get(1, "test_key");
            assert retrieved != null;
            assert retrieved.size() == 2;
            
            // Test contains
            assert cache.contains(1, "test_key");
            assert !cache.contains(1, "nonexistent_key");
            
            System.out.println("✓ L1 Cache test passed");
        } catch (Exception e) {
            System.out.println("✗ L1 Cache test failed: " + e.getMessage());
        }
    }
    
    /**
     * Test L2 cache functionality
     */
    public static void testL2Cache() {
        System.out.println("Testing L2 Cache...");
        
        try {
            L2Cache cache = new L2Cache();
            List<Movie> movies = Arrays.asList(
                new Movie(1, "Movie 1", "Action", 2020, 8.5)
            );
            
            // Test put and get
            cache.put("test_key", movies);
            List<Movie> retrieved = cache.get("test_key");
            assert retrieved != null;
            assert retrieved.size() == 1;
            
            // Test contains
            assert cache.contains("test_key");
            assert !cache.contains("nonexistent_key");
            
            System.out.println("✓ L2 Cache test passed");
        } catch (Exception e) {
            System.out.println("✗ L2 Cache test failed: " + e.getMessage());
        }
    }
    
    /**
     * Test primary store functionality
     */
    public static void testPrimaryStore() {
        System.out.println("Testing Primary Store...");
        
        try {
            PrimaryStore store = new PrimaryStore();
            Movie movie = new Movie(1, "Test Movie", "Action", 2020, 8.5);
            
            // Test add movie
            store.addMovie(movie);
            assert store.containsMovie(1);
            assert store.getTotalMovies() == 1;
            
            // Test search by genre
            List<Movie> results = store.searchByGenre("Action");
            assert results.size() == 1;
            assert results.get(0).getTitle().equals("Test Movie");
            
            // Test duplicate movie handling
            try {
                store.addMovie(movie);
                System.out.println("✗ Primary Store test failed: Should have thrown exception for duplicate");
                return;
            } catch (IllegalArgumentException e) {
                // Expected behavior
            }
            
            System.out.println("✓ Primary Store test passed");
        } catch (Exception e) {
            System.out.println("✗ Primary Store test failed: " + e.getMessage());
        }
    }
    
    /**
     * Test search functionality
     */
    public static void testSearchFunctionality() {
        System.out.println("Testing Search Functionality...");
        
        try {
            ZipReelSystem system = new ZipReelSystem();
            
            // Add test data
            system.addMovie(1, "Action Movie", "Action", 2020, 8.5);
            system.addMovie(2, "Comedy Movie", "Comedy", 2021, 7.5);
            system.addUser(1, "Test User", "Action");
            
            // Test search
            SearchResult result = system.search(1, "GENRE", "Action");
            assert result.getMovies().size() == 1;
            assert result.getCacheLevel().equals("PRIMARY");
            
            // Test cache hit
            SearchResult result2 = system.search(1, "GENRE", "Action");
            assert result2.getMovies().size() == 1;
            assert result2.getCacheLevel().equals("L1");
            
            System.out.println("✓ Search functionality test passed");
        } catch (Exception e) {
            System.out.println("✗ Search functionality test failed: " + e.getMessage());
        }
    }
    
    /**
     * Test cache eviction policies
     */
    public static void testCacheEviction() {
        System.out.println("Testing Cache Eviction...");
        
        try {
            L1Cache l1Cache = new L1Cache();
            
            // Fill L1 cache beyond capacity (5 entries)
            for (int i = 0; i < 6; i++) {
                List<Movie> movies = Arrays.asList(new Movie(i, "Movie " + i, "Action", 2020, 8.0));
                l1Cache.put(1, "key" + i, movies);
            }
            
            // First entry should be evicted
            assert !l1Cache.contains(1, "key0");
            assert l1Cache.contains(1, "key5");
            assert l1Cache.getUserCacheSize(1) == 5;
            
            System.out.println("✓ Cache eviction test passed");
        } catch (Exception e) {
            System.out.println("✗ Cache eviction test failed: " + e.getMessage());
        }
    }
    
    /**
     * Test error handling
     */
    public static void testErrorHandling() {
        System.out.println("Testing Error Handling...");
        
        try {
            CommandProcessor processor = new CommandProcessor();
            
            // Test invalid commands
            String result1 = processor.processCommand("INVALID_COMMAND");
            assert result1.contains("Invalid command");
            
            // Test malformed ADD_MOVIE
            String result2 = processor.processCommand("ADD_MOVIE 1");
            assert result2.contains("Invalid ADD_MOVIE command");
            
            // Test duplicate movie
            processor.processCommand("ADD_MOVIE 1 \"Movie\" \"Action\" 2020 8.5");
            String result3 = processor.processCommand("ADD_MOVIE 1 \"Duplicate\" \"Action\" 2020 8.5");
            assert result3.contains("already exists");
            
            System.out.println("✓ Error handling test passed");
        } catch (Exception e) {
            System.out.println("✗ Error handling test failed: " + e.getMessage());
        }
    }
}
