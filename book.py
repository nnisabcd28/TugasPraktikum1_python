class Book:
    def __init__(self, title, author, year):
        if title is None or not title.strip():
            raise ValueError("Title cannot be empty or None")
        if author is None or not author.strip():
            raise ValueError("Author cannot be empty or None")
        if not isinstance(year, int) or year <= 0:
            raise ValueError("Year must be a positive integer")
        
        self.title = title.strip()
        self.author = author.strip()
        self.year = year
    
    def __str__(self):
        return f"'{self.title}' by {self.author} ({self.year})"
    
    def __eq__(self, other):
        if not isinstance(other, Book):
            return False
        return (self.title == other.title and 
                self.author == other.author and 
                self.year == other.year)
    
    def __hash__(self):
        return hash((self.title, self.author, self.year))