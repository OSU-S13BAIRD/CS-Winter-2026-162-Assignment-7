# Author: Sam Baird
# GitHub username: OSU-S13BAIRD
# Date: 02/11/2026
# Class: INTRO TO COMPUTER SCIENCE II (CS_162_400_W2026)
# Description: Contains a Node class and a LinkedList class with recursive
#              implementations of add, remove, contains, insert, reverse,
#              and to_plain_list methods.


class Node:
    """A single element in a linked list, storing data and a next pointer."""

    def __init__(self, value):
        self.data = value
        self.next = None


class LinkedList:
    """A singly linked list with fully recursive method implementations."""

    def __init__(self):
        self._head = None

    def get_head(self):
        """Returns the first Node object in the linked list."""
        return self._head

    # ------------------------------------------------------------------ #
    #  add                                                               #
    # ------------------------------------------------------------------ #

    def _add_helper(self, value, node):
        """Walks to the tail and attaches a new node."""
        if node.next is None:
            node.next = Node(value)
        else:
            self._add_helper(value, node.next)

    def add(self, value):
        """Appends a new Node with value to the end of the list."""
        if self._head is None:
            self._head = Node(value)
        else:
            self._add_helper(value, self._head)

    # ------------------------------------------------------------------ #
    #  remove                                                            #
    # ------------------------------------------------------------------ #

    def _remove_helper(self, value, node):
        """
        Returns the head of the modified sublist with the first occurrence
        of value removed.
        """
        if node is None:
            return None
        if node.data == value:
            return node.next
        node.next = self._remove_helper(value, node.next)
        return node

    def remove(self, value):
        """Removes the first Node containing value from the list."""
        self._head = self._remove_helper(value, self._head)

    # ------------------------------------------------------------------ #
    #  contains                                                          #
    # ------------------------------------------------------------------ #

    def _contains_helper(self, value, node):
        """Returns True if any node in the sublist holds value."""
        if node is None:
            return False
        if node.data == value:
            return True
        return self._contains_helper(value, node.next)

    def contains(self, value):
        """Returns True if the list contains a Node with value."""
        return self._contains_helper(value, self._head)

    # ------------------------------------------------------------------ #
    #  insert                                                            #
    # ------------------------------------------------------------------ #

    def _insert_helper(self, value, index, position, node):
        """
        Returns the head of the sublist with value inserted at index.
        Travels by position; inserts when position matches index or list ends.
        """
        if position == index or node is None:
            new_node = Node(value)
            new_node.next = node
            return new_node
        node.next = self._insert_helper(value, index, position + 1, node.next)
        return node

    def insert(self, value, index):
        """Inserts a new Node with value at the given index."""
        self._head = self._insert_helper(value, index, 0, self._head)

    # ------------------------------------------------------------------ #
    #  reverse                                                           #
    # ------------------------------------------------------------------ #

    def _reverse_helper(self, node, prev):
        """Flips next pointers and resets head once the tail is reached."""
        if node is None:
            self._head = prev
            return
        following = node.next
        node.next = prev
        self._reverse_helper(following, node)

    def reverse(self):
        """Reverses the linked list by rearranging node pointers."""
        self._reverse_helper(self._head, None)

    # ------------------------------------------------------------------ #
    #  to_plain_list                                                     #
    # ------------------------------------------------------------------ #

    def _to_plain_list_helper(self, node, accumulator=None):
        """Accumulates node values into a list, building left to right."""
        if accumulator is None:
            accumulator = []
        if node is None:
            return accumulator
        accumulator.append(node.data)
        return self._to_plain_list_helper(node.next, accumulator)

    def to_plain_list(self):
        """Returns a plain Python list of values in linked list order."""
        return self._to_plain_list_helper(self._head)
