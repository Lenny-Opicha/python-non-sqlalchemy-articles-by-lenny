import pytest
from classes.many_to_many import Author, Magazine, Article

class TestArticle:
    def test_article_is_initialized_with_title(self):
        author = Author("Carry Bradshaw")
        magazine = Magazine("Vogue", "Fashion")
        article = Article(author, magazine, "How to wear a tutu with style")
        assert article.title == "How to wear a tutu with style"

    def test_title_is_immutable_str(self):
        author = Author("Carry Bradshaw")
        magazine = Magazine("Vogue", "Fashion")
        article = Article(author, magazine, "How to wear a tutu with style")
        with pytest.raises(AttributeError):
            article.title = "New Title"

    def test_title_length(self):
        author = Author("Carry Bradshaw")
        magazine = Magazine("Vogue", "Fashion")
        with pytest.raises(ValueError):
            Article(author, magazine, "abc")  # too short
        with pytest.raises(ValueError):
            Article(author, magazine, "a"*51)  # too long

    def test_article_has_author_and_magazine(self):
        author = Author("Carry Bradshaw")
        magazine = Magazine("Vogue", "Fashion")
        article = Article(author, magazine, "Fashion Tips")
        assert article.author == author
        assert article.magazine == magazine
