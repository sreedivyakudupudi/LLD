import java.util.*;

/**
 * Command processor for handling ZipReel system commands
 */
public class CommandProcessor {
    private ZipReelSystem system;
    
    public CommandProcessor() {
        this.system = new ZipReelSystem();
    }
    
    /**
     * Process a single command
     */
    public String processCommand(String command) {
        if (command == null || command.trim().isEmpty()) {
            return "Invalid command: Empty command";
        }
        
        String[] parts = command.trim().split("\\s+");
        String commandType = parts[0].toUpperCase();
        
        try {
            switch (commandType) {
                case "ADD_MOVIE":
                    return processAddMovie(parts);
                case "ADD_USER":
                    return processAddUser(parts);
                case "SEARCH":
                    return processSearch(parts);
                case "SEARCH_MULTI":
                    return processSearchMulti(parts);
                case "VIEW_CACHE_STATS":
                    return processViewCacheStats();
                case "CLEAR_CACHE":
                    return processClearCache(parts);
                default:
                    return "Invalid command: " + commandType;
            }
        } catch (Exception e) {
            return "Error processing command: " + e.getMessage();
        }
    }
    
    /**
     * Process ADD_MOVIE command
     */
    private String processAddMovie(String[] parts) {
        if (parts.length != 6) {
            return "Invalid ADD_MOVIE command. Usage: ADD_MOVIE <id> <title> <genre> <year> <rating>";
        }
        
        try {
            int id = Integer.parseInt(parts[1]);
            String title = parts[2].replace("\"", "");
            String genre = parts[3].replace("\"", "");
            int year = Integer.parseInt(parts[4]);
            double rating = Double.parseDouble(parts[5]);
            
            return system.addMovie(id, title, genre, year, rating);
        } catch (NumberFormatException e) {
            return "Error: Invalid number format in ADD_MOVIE command";
        }
    }
    
    /**
     * Process ADD_USER command
     */
    private String processAddUser(String[] parts) {
        if (parts.length != 4) {
            return "Invalid ADD_USER command. Usage: ADD_USER <id> <name> <preferred_genre>";
        }
        
        try {
            int id = Integer.parseInt(parts[1]);
            String name = parts[2].replace("\"", "");
            String preferredGenre = parts[3].replace("\"", "");
            
            return system.addUser(id, name, preferredGenre);
        } catch (NumberFormatException e) {
            return "Error: Invalid number format in ADD_USER command";
        }
    }
    
    /**
     * Process SEARCH command
     */
    private String processSearch(String[] parts) {
        if (parts.length != 4) {
            return "Invalid SEARCH command. Usage: SEARCH <user_id> <search_type> <search_value>";
        }
        
        try {
            int userId = Integer.parseInt(parts[1]);
            String searchType = parts[2];
            String searchValue = parts[3].replace("\"", "");
            
            SearchResult result = system.search(userId, searchType, searchValue);
            
            if (result.getMovies().isEmpty()) {
                return "No movies found";
            }
            
            StringBuilder output = new StringBuilder();
            for (Movie movie : result.getMovies()) {
                output.append(String.format("{%s} (Found in %s)\n", movie.getTitle(), result.getCacheLevel()));
            }
            return output.toString().trim();
        } catch (NumberFormatException e) {
            return "Error: Invalid number format in SEARCH command";
        }
    }
    
    /**
     * Process SEARCH_MULTI command
     */
    private String processSearchMulti(String[] parts) {
        if (parts.length != 5) {
            return "Invalid SEARCH_MULTI command. Usage: SEARCH_MULTI <user_id> <genre> <year> <min_rating>";
        }
        
        try {
            int userId = Integer.parseInt(parts[1]);
            String genre = parts[2].replace("\"", "");
            int year = Integer.parseInt(parts[3]);
            double minRating = Double.parseDouble(parts[4]);
            
            SearchResult result = system.searchMulti(userId, genre, year, minRating);
            
            if (result.getMovies().isEmpty()) {
                return "No movies found";
            }
            
            StringBuilder output = new StringBuilder();
            for (Movie movie : result.getMovies()) {
                output.append(String.format("{%s} (Found in %s)\n", movie.getTitle(), result.getCacheLevel()));
            }
            return output.toString().trim();
        } catch (NumberFormatException e) {
            return "Error: Invalid number format in SEARCH_MULTI command";
        }
    }
    
    /**
     * Process VIEW_CACHE_STATS command
     */
    private String processViewCacheStats() {
        return system.viewCacheStats();
    }
    
    /**
     * Process CLEAR_CACHE command
     */
    private String processClearCache(String[] parts) {
        if (parts.length != 2) {
            return "Invalid CLEAR_CACHE command. Usage: CLEAR_CACHE <cache_level>";
        }
        
        String cacheLevel = parts[1];
        return system.clearCache(cacheLevel);
    }
    
    /**
     * Process multiple commands from a list
     */
    public List<String> processCommands(List<String> commands) {
        List<String> results = new ArrayList<>();
        for (String command : commands) {
            results.add(processCommand(command));
        }
        return results;
    }
    
    /**
     * Get the underlying system for direct access if needed
     */
    public ZipReelSystem getSystem() {
        return system;
    }
}
