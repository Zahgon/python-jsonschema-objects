import re

import markdown
from markdown.extensions import Extension
from markdown.preprocessors import Preprocessor

try:
    from markdown import __version_info__ as markdown_version_info
except ImportError:
    from markdown import version_info as markdown_version_info




class SpecialFencedCodeExtension(Extension):
    def extendMarkdown(self, md, md_globals=None):
        """Add FencedBlockPreprocessor to the Markdown instance."""
        pass


class SpecialFencePreprocessor(Preprocessor):
    EXAMPLES = {}
    FENCED_BLOCK_RE = re.compile(
        r"""
(?P<fence>^(?:~{3,}|`{3,}))[ ]*         # Opening ``` or ~~~
(\{?\.?(?P<lang>[a-zA-Z0-9_+-]*))?[ ]*  # Optional {, and lang
# Optional highlight lines, single- or double-quote-delimited
(hl_lines=(?P<quot>"|')(?P<hl_lines>.*?)(?P=quot))?[ ]*
}?[ ]*\n                                # Optional closing }
(?P<code>.*?)(?<=\n)
(?P=fence)[ ]*$""",
        re.MULTILINE | re.DOTALL | re.VERBOSE,
    )

    def __init__(self, md):
        super(SpecialFencePreprocessor, self).__init__(md)

        self.checked_for_codehilite = False
        self.codehilite_conf = {}



if __name__ == "__main__":
    print(extract_code_blocks())
