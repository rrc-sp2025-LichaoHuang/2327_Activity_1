"""
Description: Unit tests for the Book class.
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_book.py

"""
import unittest
from genre.genre import Genre
from library_item.library_item import libraryItem

__author__ = "Lichao Huang"
__version__ = "1.0.0"

class TestlibraryItem(unittest.TestCase):
    
    """
    def test_init_valid_inputs_attributes_set(self):
        #Arrange and Act
        testlibraryItem = libraryItem("The Call of the Wild","Jack London",Genre.FICTION)
        #Assert
        self.assertEqual("The Call of the Wild",testlibraryItem.title)
        self.assertEqual("Jack London",testlibraryItem.author)
        self.assertEqual(Genre.FICTION,testlibraryItem.genre)

    def test_init_invalid_inputs_title(self):
        #Arrange Act Assert
        with self.assertRaises(ValueError):
            testlibraryItem = libraryItem("","Jack London",Genre.FICTION)

    def test_init_invalid_inputs_author(self):
        #Arrange Act Assert
        with self.assertRaises(ValueError):
            testlibraryItem = libraryItem("The Call of the Wild","",Genre.FICTION)

    def test_init_invalid_inputs_genre(self):
        #Arrange Act Assert
        with self.assertRaises(ValueError):
            testlibraryItem = libraryItem("The Call of the Wild","","aaa")
    """
    # The above part is the test of part 1.

    # Part 2 test start below.
    def test_init_part_2_valid_inputs_attributes_set(self):
        #Arrange and Act
        testlibraryItem = libraryItem("The Call of the Wild","Jack London",Genre.FICTION,123,False)
        #Assert
        self.assertEqual("The Call of the Wild",testlibraryItem.title)
        self.assertEqual("Jack London",testlibraryItem.author)
        self.assertEqual(Genre.FICTION,testlibraryItem.genre)
        self.assertEqual(123,testlibraryItem.item_id)
        self.assertEqual(False,testlibraryItem.is_borrowed)

    def test_init_part_2_empty_input_item_id(self):
                #Arrange Act Assert
        with self.assertRaises(ValueError):
            testlibraryItem = libraryItem("The Call of the Wild","Jack London",Genre.FICTION,"",False)

    def test_init_part_2_not_int_input_item_id(self):
                #Arrange Act Assert
        with self.assertRaises(ValueError):
            testlibraryItem = libraryItem("The Call of the Wild","Jack London",Genre.FICTION,"aaa",False)
    
    def test_init_part_2_invalid_input_is_borrowed(self):
                #Arrange Act Assert
        with self.assertRaises(ValueError):
            testlibraryItem = libraryItem("The Call of the Wild","Jack London",Genre.FICTION,123,"")

    # Accessor Test bellow.
    def test_title_accessor(self):
        #Arrange and Act
        testlibraryItem = libraryItem("The Call of the Wild","Jack London",Genre.FICTION,123,False)
        get_title = libraryItem.title
        get_author = libraryItem.author
        get_genre = libraryItem.genre
        get_item_id = libraryItem.item_id
        get_is_borrowed = libraryItem.is_borrowed
        # Assert
        AssertionError("The Call of the Wild",get_title)
        AssertionError("Jack London",get_author)
        AssertionError(Genre.FICTION, get_genre)
        AssertionError(123,get_item_id)
        AssertionError(False,get_is_borrowed)
