import java.util.List;

/**
 * SearchResult class to encapsulate search results with cache level information
 */
public class SearchResult {
    private List<Movie> movies;
    private String cacheLevel;
    private int totalSearches;
    
    public SearchResult(List<Movie> movies, String cacheLevel, int totalSearches) {
        this.movies = movies;
        this.cacheLevel = cacheLevel;
        this.totalSearches = totalSearches;
    }
    
    // Getters
    public List<Movie> getMovies() { return movies; }
    public String getCacheLevel() { return cacheLevel; }
    public int getTotalSearches() { return totalSearches; }
    
    // Setters
    public void setMovies(List<Movie> movies) { this.movies = movies; }
    public void setCacheLevel(String cacheLevel) { this.cacheLevel = cacheLevel; }
    public void setTotalSearches(int totalSearches) { this.totalSearches = totalSearches; }
    
    @Override
    public String toString() {
        StringBuilder sb = new StringBuilder();
        for (Movie movie : movies) {
            sb.append(String.format("{%s} (Found in %s)\n", movie.getTitle(), cacheLevel));
        }
        return sb.toString();
    }
}
