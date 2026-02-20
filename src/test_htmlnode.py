import unittest

from htmlnode import *

class TestHTMLNode(unittest.TestCase):
    def test_equal(self):
        node1 = HTMLNode("a", "some value")
        node2 = HTMLNode("a", "some value")
        self.assertEqual(node1, node2)

    def test_tag_not_equal(self):
        node1 = HTMLNode("a", "some value")
        node2 = HTMLNode("p", "some value")
        self.assertNotEqual(node1, node2)

    def test_value_not_equal(self):
        node1 = HTMLNode("a", "some value")
        node2 = HTMLNode("a", "some other value")
        self.assertNotEqual(node1, node2)

    def test_children_equal(self):
        child1a = HTMLNode("a", "some link")
        child1b = HTMLNode("p", "some paragraph")
        child2a = HTMLNode("a", "some link")
        child2b = HTMLNode("p", "some paragraph")
        children1 = []
        children2 = []
        children1.append(child1a)
        children1.append(child1b)
        children2.append(child2a)
        children2.append(child2b)
        node1 = HTMLNode("form", None, children1, None)
        node2 = HTMLNode("form", None, children2, None)
        self.assertEqual(node1, node2)

    def test_children_not_equal(self):
        child1a = HTMLNode("a", "some link")
        child1b = HTMLNode("p", "some paragraph")
        child2a = HTMLNode("a", "some link")
        child2b = HTMLNode("p", "some other paragraph")
        children1 = []
        children2 = []
        children1.append(child1a)
        children1.append(child1b)
        children2.append(child2a)
        children2.append(child2b)
        node1 = HTMLNode("form", None, children1, None)
        node2 = HTMLNode("form", None, children2, None)
        self.assertNotEqual(node1, node2)

    def test_props_equal(self):
        props1 = {"href": "https://www.google.com"}
        props2 = {"href": "https://www.google.com"}
        node1 = HTMLNode("a", "some value", None, props1)
        node2 = HTMLNode("a", "some value", None, props2)
        self.assertEqual(node1, node2)

    def test_props_not_equal(self):
        props1 = {"href": "https://www.google.com"}
        props2 = {"href": "https://www.yahoo.com"}
        node1 = HTMLNode("a", "some value", None, props1)
        node2 = HTMLNode("a", "some value", None, props2)
        self.assertNotEqual(node1, node2)

if __name__ == "__main__":
    unittest.main()