import pytest
from classes.many_to_many import Author, Magazine, Article

class TestMagazine:
    def test_magazine_name_and_category(self):
        mag = Magazine("Vogue", "Fashion")
        assert mag.name == "Vogue"
        assert mag.category == "Fashion"
        # Changing valid values
        mag.name = "GQ"
        mag.category = "Men"
        assert mag.name == "GQ"
        assert mag.category == "Men"
        # Invalid values
        with pytest.raises(ValueError):
            mag.name = "A"  # too short
        with pytest.raises(ValueError):
            mag.category = ""  # empty

    def test_article_titles_and_contributors(self):
        author1 = Author("Carry Bradshaw")
        author2 = Author("Nathaniel Hawthorne")
        mag = Magazine("Vogue", "Fashion")
        mag2 = Magazine("AD", "Architecture")
        Article(author1, mag, "Article 1")
        Article(author1, mag, "Article 2")
        Article(author2, mag2, "Article 3")

        assert mag.article_titles() == ["Article 1", "Article 2"]
        assert mag2.article_titles() == ["Article 3"]
        assert author1 in mag.contributors()
        assert author2 in mag2.contributors()

    def test_contributing_authors(self):
        author1 = Author("Carry Bradshaw")
        author2 = Author("Nathaniel Hawthorne")
        mag = Magazine("Vogue", "Fashion")
        Article(author1, mag, "A1")
        Article(author1, mag, "A2")
        Article(author1, mag, "A3")
        Article(author2, mag, "B1")

        contribs = mag.contributing_authors()
        assert author1 in contribs
        assert author2 not in contribs
