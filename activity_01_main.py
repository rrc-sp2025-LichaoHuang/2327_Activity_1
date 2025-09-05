""""
Description: A client program written to verify correctness of 
the activity classes.
"""
from genre.genre import Genre
from library_item.library_item import libraryItem

__author__ = "Lichao Huang"
__version__ = "1.0.0"
__credits__ = "COMP-2327 (268395) Intermediate Software Development"

def main():
    """Test the functionality of the methods encapsulated 
    in this project.
    """ 
    # In the statements coded below, ensure that any statement that could result 
    # in an exception is handled.  When exceptions are 'caught', display the exception 
    # message to the console.

    # 1. Code a statement which creates an instance of the LibraryItem class with valid inputs.
    # Use your own unique valid values for the inputs to the class.
    
    # The following code has been modified in part 2 to add two attributes.
    Million_Pound = libraryItem("The Million Pound Bank Note", "Mark Twain", 
                                Genre.FICTION, 123, True)

    # 2. Using the instance defined above, and the class Accessors, print 
    # each of the attributes of the LibraryItem instance.
    
    print(f"Title:{Million_Pound.title}") # Print title.

    print(f"Author:{Million_Pound.author}") # Print Author.

    print(f"Genre:{Million_Pound.genre}") # Print Genre.
    
    #Part 2
    print(f"item_id:{Million_Pound.item_id}") # Print item_id.

    print(f"borrowed statue:{Million_Pound.is_borrowed}") # Print is_borrowed.
    
    

    # 3. Code a statement which creates an instance of the LibraryItem class with one or more invalid inputs.
    # Use your own unique valid values for the inputs to the class.

    # Input a invalid Genre, raise an ValueError.
    
    # The following is the code for part 1.
    """
    try:
        Million_Pound_invalid_Genre = libraryItem("The Million Pound Bank Note",
                                                   "Mark Twain","aaa")
    except ValueError as e:
        print(e)

    # Input empty Title, raise an ValueError.
    try:
        Million_Pound_invalid_Title = libraryItem("", "Mark Twain",Genre.FICTION)
    except ValueError as e:
        print(e)

    # Input empty Author, raise an ValueError.
    try:
        Million_Pound_invalid_Author = libraryItem("The Million Pound Bank Note", "",
                                                   Genre.FICTION)
    except ValueError as e:
        print(e)
    """

    # The following is the code for part 2.
    # Input empty is_borrowed, raise an ValueError.
    try:
        Million_Pound_invalid_Genre = libraryItem("The Million Pound Bank Note",
                                                   "Mark Twain",Genre.FICTION,123,"")
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()