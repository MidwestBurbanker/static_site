import unittest
from htmlnode import HTMLNode, LeafNode

class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode(
            "a",
            "Click me",
            None,
            {"href": "https://www.google.com", "target": "_blank"},
        )
        self.assertEqual(
            node.props_to_html(),
            ' href="https://www.google.com" target="_blank"',
        )

    def test_props_is_None(self):
        node = HTMLNode(
            "v",
            "Tomorrow Comes",
            None,
            None,
        )
        self.assertEqual(
            node.props_to_html(),
            ""
        )

    def test_no_children_or_props(self):
        node = HTMLNode(
            "b",
            "Goodbye!",
        )
        self.assertIsNone(node.children)
        self.assertIsNone(node.props)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_props(self):
        node = LeafNode("a", "Hello, Goodbye!", {"href": "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Hello, Goodbye!</a>')

    def test_no_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Make it stop!")
        self.assertEqual(node.to_html(), "Make it stop!")

if __name__ == "__main__":
    unittest.main()
