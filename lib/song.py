class Song:
    # Class attributes shared by every Song object
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artists_count = {}
    artist_count = artists_count  # Compatibility with starter tests

    def __init__(self, name, artist, genre):
        # Instance attributes
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update library statistics whenever a song is created
        self.add_song_to_count()
        self.add_to_genres(genre)
        self.add_to_artists(artist)
        self.add_to_genre_count(genre)
        self.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increase the total number of songs."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Store each genre only once."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Store each artist only once."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Count songs belonging to each genre."""
        if genre in cls.genre_count:
            cls.genre_count[genre] += 1
        else:
            cls.genre_count[genre] = 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Count songs belonging to each artist."""
        if artist in cls.artists_count:
            cls.artists_count[artist] += 1
        else:
            cls.artists_count[artist] = 1

        # Keep the singular name used by the starter tests updated too.
        if cls.artist_count is not cls.artists_count:
            if artist in cls.artist_count:
                cls.artist_count[artist] += 1
            else:
                cls.artist_count[artist] = 1

    def __repr__(self):
        return f"{self.name} by {self.artist} ({self.genre})"
