import java.util.*;

/**
 * Driver class for ZipReel movie content management system
 * Demonstrates the functionality with sample commands
 */
public class ZipReelDriver {
    public static void main(String[] args) {
        CommandProcessor processor = new CommandProcessor();
        
        System.out.println("=== ZipReel Movie Content Management System ===");
        System.out.println("Multi-level caching system for efficient movie searches\n");
        
        // Sample commands for demonstration
        List<String> sampleCommands = Arrays.asList(
            "ADD_MOVIE 1 \"Inception\" \"Sci-Fi\" 2010 9.5",
            "ADD_MOVIE 2 \"The Dark Knight\" \"Action\" 2008 9.0",
            "ADD_MOVIE 3 \"Interstellar\" \"Sci-Fi\" 2014 8.6",
            "ADD_MOVIE 4 \"Pulp Fiction\" \"Crime\" 1994 8.9",
            "ADD_MOVIE 5 \"The Godfather\" \"Crime\" 1972 9.2",
            "ADD_MOVIE 6 \"Avatar\" \"Sci-Fi\" 2009 7.8",
            "ADD_MOVIE 7 \"Titanic\" \"Romance\" 1997 7.8",
            "ADD_MOVIE 8 \"The Matrix\" \"Sci-Fi\" 1999 8.7",
            "ADD_MOVIE 9 \"Forrest Gump\" \"Drama\" 1994 8.8",
            "ADD_MOVIE 10 \"The Shawshank Redemption\" \"Drama\" 1994 9.3",
            
            "ADD_USER 1 \"John\" \"Action\"",
            "ADD_USER 2 \"Alice\" \"Sci-Fi\"",
            "ADD_USER 3 \"Bob\" \"Drama\"",
            
            "SEARCH 1 GENRE \"Action\"",
            "SEARCH 2 GENRE \"Sci-Fi\"",
            "SEARCH 1 GENRE \"Action\"",
            "SEARCH 2 TITLE \"Inception\"",
            "SEARCH 3 GENRE \"Drama\"",
            "SEARCH 1 YEAR \"2008\"",
            
            "SEARCH_MULTI 1 \"Action\" 2008 8.5",
            "SEARCH_MULTI 2 \"Sci-Fi\" 2010 9.0",
            "SEARCH_MULTI 3 \"Drama\" 1994 8.5",
            
            "VIEW_CACHE_STATS",
            
            "CLEAR_CACHE L1",
            "VIEW_CACHE_STATS"
        );
        
        // Process and display results
        for (String command : sampleCommands) {
            System.out.println("Command: " + command);
            String result = processor.processCommand(command);
            System.out.println("Result: " + result);
            System.out.println("---");
        }
        
        // Interactive mode
        System.out.println("\n=== Interactive Mode ===");
        System.out.println("Enter commands (type 'exit' to quit):");
        
        Scanner scanner = new Scanner(System.in);
        while (true) {
            System.out.print("> ");
            String input = scanner.nextLine().trim();
            
            if (input.equalsIgnoreCase("exit")) {
                break;
            }
            
            if (!input.isEmpty()) {
                String result = processor.processCommand(input);
                System.out.println(result);
            }
        }
        
        scanner.close();
        System.out.println("Goodbye!");
    }
    
    /**
     * Run a specific set of commands for testing
     */
    public static void runTestCommands() {
        CommandProcessor processor = new CommandProcessor();
        
        // Test basic functionality
        System.out.println("=== Testing Basic Functionality ===");
        
        // Add movies
        System.out.println(processor.processCommand("ADD_MOVIE 1 \"Test Movie\" \"Action\" 2020 8.5"));
        System.out.println(processor.processCommand("ADD_MOVIE 2 \"Another Movie\" \"Comedy\" 2021 7.5"));
        
        // Add users
        System.out.println(processor.processCommand("ADD_USER 1 \"Test User\" \"Action\""));
        
        // Test searches
        System.out.println(processor.processCommand("SEARCH 1 GENRE \"Action\""));
        System.out.println(processor.processCommand("SEARCH 1 TITLE \"Test Movie\""));
        
        // Test cache stats
        System.out.println(processor.processCommand("VIEW_CACHE_STATS"));
        
        // Test multi-search
        System.out.println(processor.processCommand("SEARCH_MULTI 1 \"Action\" 2020 8.0"));
        
        // Test error handling
        System.out.println(processor.processCommand("SEARCH 999 GENRE \"Action\""));
        System.out.println(processor.processCommand("ADD_MOVIE 1 \"Duplicate\" \"Action\" 2020 8.5"));
    }
}
