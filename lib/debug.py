# debug.py
# Interactive testing for your Articles project

from classes.many_to_many import Author, Magazine, Article

def main():
    print("\n--- Debug Session Started ---\n")
    
    # Create Authors
    carry = Author("Carry Bradshaw")
    nathaniel = Author("Nathaniel Hawthorne")
    print(f"Authors created: {carry.name}, {nathaniel.name}")

    # Create Magazines
    vogue = Magazine("Vogue", "Fashion")
    ad = Magazine("AD", "Architecture")
    print(f"Magazines created: {vogue.name} ({vogue.category}), {ad.name} ({ad.category})")

    # Add Articles
    article1 = carry.add_article(vogue, "How to wear a tutu with style")
    article2 = carry.add_article(vogue, "Dating life in NYC")
    article3 = carry.add_article(ad, "2023 Eccentric Design Trends")
    article4 = nathaniel.add_article(ad, "Carrara Marble is so 2020")

    # Inspect Articles
    print("\n--- Articles ---")
    for article in [article1, article2, article3, article4]:
        print(f"{article.title} | Author: {article.author.name} | Magazine: {article.magazine.name}")

    # Author's articles and magazines
    print("\n--- Author Data ---")
    print(f"{carry.name} articles: {[a.title for a in carry.articles()]}")
    print(f"{carry.name} magazines: {[m.name for m in carry.magazines()]}")
    print(f"{carry.name} topic areas: {carry.topic_areas()}")

    # Magazine's articles and contributors
    print("\n--- Magazine Data ---")
    for mag in [vogue, ad]:
        print(f"{mag.name} articles: {[a.title for a in mag.articles()]}")
        print(f"{mag.name} contributors: {[a.name for a in mag.contributors()]}")
        print(f"{mag.name} contributing authors (>2 articles): {[a.name for a in mag.contributing_authors()]}")

    print("\n--- Debug Session End ---\n")


if __name__ == "__main__":
    main()
