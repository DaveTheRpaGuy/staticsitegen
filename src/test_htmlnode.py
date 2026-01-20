import unittest

from htmlnode import *

class TestHTMLNode(unittest.TestCase):
    def test_equal(self):
        #TODO: I need to figure out how to add the needed inputs for HTML Node
        # such as for the dictionary of properties
        # not sure if I need to do equals comparison but I might as well add that
        # but mainly need to make sure props_to_html works
        node1 = HTMLNode("a", "some value")
        node2 = HTMLNode("a", "some value")
        self.assertEqual(node1, node2)

if __name__ == "__main__":
    unittest.main()