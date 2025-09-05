""""
Description: A class to manage LibraryItem objects.
"""
from genre.genre import Genre

__author__ = "Lichao Huang"
__version__ = "1.0.0"

class libraryItem:
    """Description/purpose of the function.

    Args:
        title(str): Record the title of the book.
        author(str): Record the author or the book.
        genre(Genre(Enum)): Define the genre of the book.

    Returns:
        None

    Raises:
        ValueError: title is empty

    """

    def __init__(self, title: str, author: str, genre: Genre):
        """
        
        """
        if len(title.strip()) > 0:
            self.__title = title
        else:
            raise ValueError("Title cannot be blank.")
        if len(author.strip()) > 0:
            self.__author = author
        else:
            raise ValueError("Author cannot be blank.")
        if isinstance(genre,Genre):
            self.__genre = genre
        else:
            raise ValueError("Invalid Genre.")
    @property
    # Return the title of the book.
    def title(self) -> str:
        """
        
        """
        return self.__title
    @property
    # Return the author's name
    def author(self) -> str:
        """
        
        """
        return self.__author
    @property
    # Return th genre of the book.
    def genre(self) -> Genre:
        """
        
        """
        return self.__genre