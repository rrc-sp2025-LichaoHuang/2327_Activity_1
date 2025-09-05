""""
Description: A client program written to verify correctness of 
the activity classes.
"""
__author__ = "Lichao Huang"
__version__ = "1.0.0"
__credits__ = "Lichao Huang"

from genre.genre import Genre
from library_item.library_item import libraryItem

def main():
    """Test the functionality of the methods encapsulated 
    in this project.
    """ 
    # In the statements coded below, ensure that any statement that could result 
    # in an exception is handled.  When exceptions are 'caught', display the exception 
    # message to the console.

    # 1. Code a statement which creates an instance of the LibraryItem class with valid inputs.
    # Use your own unique valid values for the inputs to the class.
    Million_Pound = libraryItem("The Million Pound Bank Note", "Mark Twain",Genre.FICTION)

    # 2. Using the instance defined above, and the class Accessors, print 
    # each of the attributes of the LibraryItem instance.
    print(f"Title:{Million_Pound.title}")
    print(f"Author:{Million_Pound.author}")
    print(f"Genre:{Million_Pound.genre}")
    

    # 3. Code a statement which creates an instance of the LibraryItem class with one or more invalid inputs.
    # Use your own unique valid values for the inputs to the class.
    """
    input a invalid Genre, raise an ValueError
    """
    try:
        Million_Pound_invalid_Genre = libraryItem("The Million Pound Bank Note",
                                                   "Mark Twain","aaa")
    except ValueError as e:
        print(e)
    """
    input empty Title, raise an ValueError
    """
    try:
        Million_Pound_invalid_Title = libraryItem("", "Mark Twain",Genre.FICTION)
    except ValueError as e:
        print(e)
    """
    input empty Author, raise an ValueError
    """
    try:
        Million_Pound_invalid_Author = libraryItem("The Million Pound Bank Note", "",
                                                   Genre.FICTION)
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()