"""
Description: Unit tests for the Book class.
Usage: To execute all tests in the terminal execute 
the following command:
    python -m unittest tests/test_book.py

"""
__author__ = "Lichao Huang"
__version__ = "1.0.0"

import unittest
from genre.genre import Genre
from library_item.library_item import libraryItem

class TestlibraryItem(unittest.TestCase):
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