import unittest

from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_equal(self):
        node1 = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node1, node2)

    def test_text_not_equal(self):
        node1 = TextNode("This is text one", TextType.PLAIN)
        node2 = TextNode("This is text two", TextType.PLAIN)
        self.assertNotEqual(node1, node2)
    
    def test_text_type_not_equal(self):
        node1 = TextNode("This is text", TextType.PLAIN)
        node2 = TextNode("This is text", TextType.BOLD)
        self.assertNotEqual(node1, node2)

    def test_link_equal(self):
        node1 = TextNode("Some link text", TextType.LINK, "https://boot.dev")
        node2 = TextNode("Some link text", TextType.LINK, "https://boot.dev")
        self.assertEqual(node1, node2)
    
    def test_link_text_not_equal(self):
        node1 = TextNode("Some link text", TextType.LINK, "https://boot.dev")
        node2 = TextNode("Some other link text", TextType.LINK, "https://boot.dev")
        self.assertNotEqual(node1, node2)

    def test_link_url_not_equal(self):
        node1 = TextNode("some link text", TextType.LINK, "https://boot.dev")
        node2 = TextNode("some link text", TextType.LINK, "https://booter.dev")
        self.assertNotEqual(node1, node2)

    def test_image_equal(self):
        node1 = TextNode("Some image text", TextType.IMAGE, "https://boot.dev")
        node2 = TextNode("Some image text", TextType.IMAGE, "https://boot.dev")
        self.assertEqual(node1, node2)

    def test_image_text_not_equal(self):
        node1 = TextNode("Some image text", TextType.IMAGE, "https://boot.dev")
        node2 = TextNode("Some other image text", TextType.IMAGE, "https://boot.dev")
        self.assertNotEqual(node1, node2)

    def test_image_url_not_equal(self):
        node1 = TextNode("some link text", TextType.IMAGE, "https://boot.dev")
        node2 = TextNode("some link text", TextType.IMAGE, "https://booter.dev")
        self.assertNotEqual(node1, node2)

    def test_link_not_equal_to_image(self):
        node1 = TextNode("Some text", TextType.LINK, "https://boot.dev")
        node2 = TextNode("Some text", TextType.IMAGE, "https://boot.dev")
        self.assertNotEqual(node1, node2)

    def test_bold_not_equal_to_italic(self):
        node1 = TextNode("some text", TextType.BOLD)
        node2 = TextNode("some text", TextType.ITALIC)
        self.assertNotEqual(node1, node2)
    
    def test_code_not_equal_to_plain(self):
        node1 = TextNode("some text", TextType.CODE)
        node2 = TextNode("some text", TextType.PLAIN)
        self.assertNotEqual(node1, node2)

if __name__ == "__main__":
    unittest.main()