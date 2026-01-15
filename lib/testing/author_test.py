import pytest
from classes.many_to_many import Author, Magazine, Article

class TestAuthor:
    def test_author_is_initialized_with_name(self):
        author = Author("Carry Bradshaw")
        assert author.name == "Carry Bradshaw"

    def test_name_is_immutable_string(self):
        author = Author("Carry Bradshaw")
        with pytest.raises(AttributeError):
            author.name = "ActuallyTopher"

    def test_add_article_creates_article(self):
        author = Author("Carry Bradshaw")
        magazine = Magazine("Vogue", "Fashion")
        article = author.add_article(magazine, "How to wear a tutu with style")
        assert article in author.articles()
        assert article.title == "How to wear a tutu with style"
        assert article.author == author
        assert article.magazine == magazine

    def test_magazines_and_topic_areas_are_unique(self):
        author = Author("Carry Bradshaw")
        m1 = Magazine("Vogue", "Fashion")
        m2 = Magazine("AD", "Architecture")
        author.add_article(m1, "Article 1")
        author.add_article(m1, "Article 2")
        author.add_article(m2, "Article 3")
        mags = author.magazines()
        areas = author.topic_areas()
        assert len(mags) == 2
        assert "Vogue" in [m.name for m in mags]
        assert "AD" in [m.name for m in mags]
        assert len(set(areas)) == len(areas)
