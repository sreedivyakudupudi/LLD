/**
 * Simple test to demonstrate the specific commands requested
 */
public class SimpleTest {
    public static void main(String[] args) {
        CommandProcessor processor = new CommandProcessor();
        
        System.out.println("=== ZipReel System Demo ===");
        System.out.println();
        
        // Test the specific commands provided
        String[] commands = {
            "ADD_MOVIE 1 \"Inception\" \"Sci-Fi\" 2010 9.5",
            "ADD_USER 1 \"John\" \"Action\"",
            "SEARCH 1 GENRE \"Action\"",
            "SEARCH_MULTI 1 \"Action\" 2020 8.0"
        };
        
        for (String command : commands) {
            System.out.println("Command: " + command);
            String result = processor.processCommand(command);
            System.out.println("Output: " + result);
            System.out.println();
        }
        
        // Add some Action movies to demonstrate the search
        System.out.println("Adding some Action movies for demonstration...");
        processor.processCommand("ADD_MOVIE 2 \"The Dark Knight\" \"Action\" 2008 9.0");
        processor.processCommand("ADD_MOVIE 3 \"Mad Max\" \"Action\" 2020 8.5");
        processor.processCommand("ADD_MOVIE 4 \"John Wick\" \"Action\" 2014 7.4");
        
        System.out.println();
        System.out.println("Now testing searches again...");
        
        // Test searches again
        String[] searchCommands = {
            "SEARCH 1 GENRE \"Action\"",
            "SEARCH_MULTI 1 \"Action\" 2020 8.0",
            "VIEW_CACHE_STATS"
        };
        
        for (String command : searchCommands) {
            System.out.println("Command: " + command);
            String result = processor.processCommand(command);
            System.out.println("Output: " + result);
            System.out.println();
        }
    }
}
