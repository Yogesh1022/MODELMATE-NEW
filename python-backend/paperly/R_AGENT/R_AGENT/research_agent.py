# research_agent.py
import requests
import feedparser
import urllib.parse
from datetime import datetime
import csv
import os

def search_papers(query, limit=5):
    base_url = "http://export.arxiv.org/api/query"
    encoded_query = urllib.parse.quote(query)
    search_query = f"search_query=all:{encoded_query}&start=0&max_results={limit}"
    full_url = f"{base_url}?{search_query}"

    try:
        feed = feedparser.parse(full_url)
        results = []

        for entry in feed.entries:
            title = entry.title
            abstract = entry.summary.replace("\n", " ").strip()
            authors = [author.name for author in entry.authors]
            year = entry.published.split("-")[0]
            url = entry.link

            results.append({
                "title": title,
                "authors": authors,
                "abstract": abstract,
                "year": year,
                "url": url
            })

        return results

    except Exception as e:
        return [{"title": f"Error: {str(e)}", "authors": [], "year": "", "abstract": "", "url": ""}]

def save_query_to_txt(query):
    with open("query_history.txt", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {query}\n")

def save_results_to_csv(query, results):
    csv_file = "search_results_log.csv"
    file_exists = os.path.exists(csv_file)

    with open(csv_file, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Timestamp", "Query", "Title", "Authors", "Abstract", "Year", "URL"])
        for paper in results:
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                query,
                paper.get("title", ""),
                ", ".join(paper.get("authors", [])),
                (paper.get("abstract", "") or "No abstract").replace("\n", " ")[:500],
                paper.get("year", ""),
                paper.get("url", "")
            ])

def display_results(results):
    print("\n📚 Top Research Papers:\n")
    for i, paper in enumerate(results, 1):
        print(f"{i}. 📄 Title: {paper['title']}")
        print(f"   👨‍🔬 Authors: {', '.join(paper['authors'])}")
        print(f"   📅 Year: {paper['year']}")
        print(f"   🧠 Abstract: {paper['abstract'][:300]}{'...' if len(paper['abstract']) > 300 else ''}")
        print(f"   🔗 URL: {paper['url']}\n")

def main():
    print("🤖 Welcome to the CLI Research Agent!")
    while True:
        query = input("\n🔍 Enter your research topic (or type 'exit' to quit): ").strip()
        if query.lower() == 'exit':
            print("👋 Exiting Research Agent. Bye!")
            break

        print("⏳ Searching arXiv for top papers...")
        results = search_papers(query)

        if results:
            display_results(results)
            save_query_to_txt(query)
            save_results_to_csv(query, results)
            print("✅ Results saved to CSV and TXT.\n")
        else:
            print("⚠️ No results found or something went wrong.")

if __name__ == "__main__":
    main()
