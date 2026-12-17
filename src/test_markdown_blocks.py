import unittest
import re
from enum import Enum
from markdown_blocks import markdown_to_blocks, block_to_block_type, markdown_to_html_node, BlockType

class TestMarkdownBlocks(unittest.TestCase):

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_excessive_newlines(self):
        md = """
    This is block 1.




    This is block 2.
    """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is block 1.",
                "This is block 2.",
            ],
        )

    def test_markdown_to_blocks_whitespace_stripping(self):
        md = "   # Heading with leading spaces   \n\n   Paragraph with spaces and tabs\t   "
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "# Heading with leading spaces",
                "Paragraph with spaces and tabs",
            ],
        )

    def test_markdown_to_blocks_single_block(self):
        md = "Just a single paragraph without any splits."
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "Just a single paragraph without any splits.",
            ],
        )

    def test_markdown_to_blocks_empty(self):
        md = "   \n\n   \n\n   "
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, [])

    def test_simple_heading(self):
        result = block_to_block_type("# CHAPTER 1")
        self.assertEqual(result, BlockType.HEADING)

    def test_simple_code_block(self):
        result = block_to_block_type('```\nprint("This is a code block")\ny=42\n```')
        self.assertEqual(result, BlockType.CODE)

    def test_simple_multiline_quote(self):
        result = block_to_block_type(">To do everything right and still fail,\n>That's life.")
        self.assertEqual(result, BlockType.QUOTE)

    def test_simple_multiline_quote_fail_no_second_arrow(self):
        result = block_to_block_type(">The answer to the universe,\nIs 42.")
        self.assertEqual(result, BlockType.PARAGRAPH)

    def test_simple_ulist(self):
        result = block_to_block_type("- groceries\n- laundry\n- world domination")
        self.assertEqual(result, BlockType.ULIST)

    def test_simple_ulist_fail_no_dash_somewhere(self):
        result = block_to_block_type("- college\n-work\n- profit?")
        self.assertEqual(result, BlockType.PARAGRAPH)

    def test_simple_olist(self):
        result = block_to_block_type("1. groceries\n2. laundry\n3. world domination")
        self.assertEqual(result, BlockType.OLIST)

    def test_simple_olist_fail_no_number_somewhere(self):
        result = block_to_block_type("1. college\n3. work\n4. profit?")
        self.assertEqual(result, BlockType.PARAGRAPH)

    def test_simple_paragraph(self):
        result = block_to_block_type("What a long assignment.")
        self.assertEqual(result, BlockType.PARAGRAPH)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
    """

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings(self):
        md = "# Title\n\n### A **bold** heading\n\n###### Smallest"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Title</h1><h3>A <b>bold</b> heading</h3><h6>Smallest</h6></div>",
        )

    def test_ordered_list(self):
        md = "1. first\n2. second with _italic_\n3. third with `code`"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>first</li><li>second with <i>italic</i></li><li>third with <code>code</code></li></ol></div>",
        )

    def test_ordered_list_two_digit_numbers(self):
        items = [f"{i}. item {i}" for i in range(1, 11)]
        md = "\n".join(items)
        node = markdown_to_html_node(md)
        html = node.to_html()
        expected_items = "".join(f"<li>item {i}</li>" for i in range(1, 11))
        self.assertEqual(html, f"<div><ol>{expected_items}</ol></div>")

    def test_unordered_list(self):
        md = "- first\n- second with **bold**\n- third"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>first</li><li>second with <b>bold</b></li><li>third</li></ul></div>",
        )

    def test_quote(self):
        md = ">first line\n> second line with _italic_"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>first line second line with <i>italic</i></blockquote></div>",
        )

    def test_mixed_document(self):
        md = "# Title\n\nSome text\nover two lines\n\n- a\n- b\n\n>quoted"
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Title</h1><p>Some text over two lines</p><ul><li>a</li><li>b</li></ul><blockquote>quoted</blockquote></div>",
        )
