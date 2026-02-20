import unittest

from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):
    def test_leaf_tag_not_equal(self):
        node1 = LeafNode("p", "Hello, world!")
        node2 = LeafNode("a", "Hello, world!")
        self.assertNotEqual(node1, node2)
    
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_p_with_props(self):
        props = {"class": "max-w-3xl font-mono"}
        node = LeafNode("p", "bootdev run", props)
        self.assertEqual(node.to_html(), '<p class="max-w-3xl font-mono">bootdev run</p>')
    
    def test_leaf_to_html_a(self):
        props = {"href": "https://www.google.com"}
        node = LeafNode("a", "some link", props)
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">some link</a>')

    def test_leaf_to_html_span(self):
        node = LeafNode("span", "some span")
        self.assertEqual(node.to_html(), '<span>some span</span>')

    def test_leaf_to_html_img(self):
        props = {
            "loading": "lazy",
            "src": "https://storage.googleapis.com/someimage.jpg",
            "alt": "user avatar",
            "class": "absolute left-1/4"
        }
        node = LeafNode("img", "", props)
        self.assertEqual(node.to_html(), '<img loading="lazy" src="https://storage.googleapis.com/someimage.jpg" alt="user avatar" class="absolute left-1/4"></img>')

if __name__ == "__main__":
    unittest.main()