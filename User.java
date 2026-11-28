/**
 * User class representing a user entity in the ZipReel system
 */
public class User {
    private int id;
    private String name;
    private String preferredGenre;
    
    public User(int id, String name, String preferredGenre) {
        this.id = id;
        this.name = name;
        this.preferredGenre = preferredGenre;
    }
    
    // Getters
    public int getId() { return id; }
    public String getName() { return name; }
    public String getPreferredGenre() { return preferredGenre; }
    
    // Setters
    public void setId(int id) { this.id = id; }
    public void setName(String name) { this.name = name; }
    public void setPreferredGenre(String preferredGenre) { this.preferredGenre = preferredGenre; }
    
    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (obj == null || getClass() != obj.getClass()) return false;
        User user = (User) obj;
        return id == user.id;
    }
    
    @Override
    public int hashCode() {
        return Integer.hashCode(id);
    }
    
    @Override
    public String toString() {
        return String.format("User{id=%d, name='%s', preferredGenre='%s'}", 
                           id, name, preferredGenre);
    }
}
