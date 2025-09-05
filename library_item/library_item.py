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
        ValueError: title is empty, 
                    author is empty, 
                    genre invalid, 
                    item_id empty, 
                    item_id is not int, 
                    is_borrowed invalid

    """

    def __init__(self, title: str, author: str, genre: Genre, item_id: int, is_borrowed: bool):
        # Initializes the class and returns a valueError if the input value is illegal.
        # Initialize title, raise ValueError when title is empty.
        if len(title.strip()) > 0:
            self.__title = title
        else:
            raise ValueError("Title cannot be blank.")
        # Initialize author, raise ValueError when author is empty.
        if len(author.strip()) > 0:
            self.__author = author
        else:
            raise ValueError("Author cannot be blank.")
        # Initialize genre, raise ValueError when genre invalid.
        if isinstance(genre,Genre):
            self.__genre = genre
        else:
            raise ValueError("Invalid Genre.")
        # Initialize item id, raise ValueError when input is empty or not an int.
        if len(str(item_id).strip()) is 0:
            raise ValueError("Item ID cannot be blank.")
        if isinstance(item_id,int):
            self.__item_id = item_id
        else:
            raise ValueError("Item ID must be an int.")
        # Initialize is_borrowed, raise ValueError when input is empty.
        if isinstance(is_borrowed,bool):
            self.__is_borrowed = is_borrowed
        else:
            raise ValueError("Is_borrowed need to be entered as True or False.")
        
    @property
    # Return the title of the book.
    def title(self) -> str:
        return self.__title
    @property
    # Return the author's name
    def author(self) -> str:
        return self.__author
    @property
    # Return the genre of the book.
    def genre(self) -> Genre:
        return self.__genre
    @property
    # Return the item ID of the book.
    def item_id(self) -> int:
        return self.__item_id
    @property
    # return the statue of the book.
    def is_borrowed(self) -> bool:
        return self.__is_borrowed