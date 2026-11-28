import java.util.*;
import java.util.stream.Collectors;

/**
 * Primary Store implementation for storing all movie data in memory
 */
public class PrimaryStore {
    private Map<Integer, Movie> moviesById;
    private Map<String, List<Movie>> moviesByTitle;
    private Map<String, List<Movie>> moviesByGenre;
    private Map<Integer, List<Movie>> moviesByYear;
    private List<Movie> allMovies;
    
    public PrimaryStore() {
        this.moviesById = new HashMap<>();
        this.moviesByTitle = new HashMap<>();
        this.moviesByGenre = new HashMap<>();
        this.moviesByYear = new HashMap<>();
        this.allMovies = new ArrayList<>();
    }
    
    /**
     * Add a movie to the primary store
     */
    public void addMovie(Movie movie) {
        if (moviesById.containsKey(movie.getId())) {
            throw new IllegalArgumentException("Movie with ID " + movie.getId() + " already exists");
        }
        
        moviesById.put(movie.getId(), movie);
        allMovies.add(movie);
        
        // Index by title
        moviesByTitle.computeIfAbsent(movie.getTitle().toLowerCase(), k -> new ArrayList<>()).add(movie);
        
        // Index by genre
        moviesByGenre.computeIfAbsent(movie.getGenre().toLowerCase(), k -> new ArrayList<>()).add(movie);
        
        // Index by year
        moviesByYear.computeIfAbsent(movie.getReleaseYear(), k -> new ArrayList<>()).add(movie);
    }
    
    /**
     * Get movie by ID
     */
    public Movie getMovieById(int id) {
        return moviesById.get(id);
    }
    
    /**
     * Search movies by title
     */
    public List<Movie> searchByTitle(String title) {
        return moviesByTitle.getOrDefault(title.toLowerCase(), new ArrayList<>());
    }
    
    /**
     * Search movies by genre
     */
    public List<Movie> searchByGenre(String genre) {
        return moviesByGenre.getOrDefault(genre.toLowerCase(), new ArrayList<>());
    }
    
    /**
     * Search movies by release year
     */
    public List<Movie> searchByYear(int year) {
        return moviesByYear.getOrDefault(year, new ArrayList<>());
    }
    
    /**
     * Search movies by multiple filters
     */
    public List<Movie> searchMultiFilter(String genre, Integer year, Double minRating) {
        return allMovies.stream()
                .filter(movie -> genre == null || movie.getGenre().equalsIgnoreCase(genre))
                .filter(movie -> year == null || movie.getReleaseYear() == year)
                .filter(movie -> minRating == null || movie.getRating() >= minRating)
                .collect(Collectors.toList());
    }
    
    /**
     * Get all movies
     */
    public List<Movie> getAllMovies() {
        return new ArrayList<>(allMovies);
    }
    
    /**
     * Check if movie exists by ID
     */
    public boolean containsMovie(int id) {
        return moviesById.containsKey(id);
    }
    
    /**
     * Get total number of movies
     */
    public int getTotalMovies() {
        return allMovies.size();
    }
    
    /**
     * Get movies by genre (case-insensitive partial match)
     */
    public List<Movie> searchByGenrePartial(String genre) {
        String lowerGenre = genre.toLowerCase();
        return allMovies.stream()
                .filter(movie -> movie.getGenre().toLowerCase().contains(lowerGenre))
                .collect(Collectors.toList());
    }
    
    /**
     * Get movies by title (case-insensitive partial match)
     */
    public List<Movie> searchByTitlePartial(String title) {
        String lowerTitle = title.toLowerCase();
        return allMovies.stream()
                .filter(movie -> movie.getTitle().toLowerCase().contains(lowerTitle))
                .collect(Collectors.toList());
    }
}
