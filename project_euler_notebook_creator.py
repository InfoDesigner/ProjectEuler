import re
import html
import time
from curl_cffi import requests
import nbformat as nbf
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
import sqlite3
from typing import Any


# Ensure the SQLite database has the required schema
_DB_PATH = os.path.join(os.path.dirname(__file__), "euler.db")




def get_title(soup: BeautifulSoup) -> str:
    """
    Extracts the Project Euler problem title a parsed page soup.
    """
    title_element = soup.find('h2')
    if title_element is None:
        raise ValueError("Could not find <h2> title element in the page source.")
    return title_element.get_text().strip().replace(":", "-")



def _ensure_schema():
    
    con = sqlite3.connect(_DB_PATH)
    cur = con.cursor()
    
    # Create table if it doesn't exist (including html_content column)
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS problems (
            problem_num INTEGER PRIMARY KEY,
            answer TEXT,
            solved INT,
            runtime_sec REAL,
            html_content TEXT
        )
        """
    )
    

    con.commit()
    con.close()

# Helper to retrieve cached HTML for a problem
def _get_html(problem_id: int) -> str | None:
    con = sqlite3.connect(_DB_PATH)
    cur = con.cursor()
    cur.execute("SELECT html_content FROM problems WHERE problem_num = ?", (problem_id,))
    row = cur.fetchone()
    con.close()
    return row[0] if row and row[0] else None

# Helper to store raw HTML for a problem (insert or update)
def _set_html(problem_id: int, html_content: str) -> None:
    con = sqlite3.connect(_DB_PATH)
    cur = con.cursor()
    # Insert if not exists, else update
    cur.execute(
        "INSERT INTO problems (problem_num, html_content) VALUES (?, ?) "
        "ON CONFLICT(problem_num) DO UPDATE SET html_content=excluded.html_content",
        (problem_id, html_content)
    )
    con.commit()
    con.close()

# Back‑fill HTML for all existing rows in the DB (run once at import)
def _backfill_all_html():
    con = sqlite3.connect(_DB_PATH)
    cur = con.cursor()
    cur.execute("SELECT problem_num FROM problems")
    ids = [row[0] for row in cur.fetchall()]
    con.close()
    for pid in ids:
        if _get_html(pid) is None:
            url = f"https://projecteuler.net/problem={pid}"
            try:
                resp = requests.get(url, impersonate="chrome")
                if resp.status_code == 200:
                    _set_html(pid, resp.text)
            except Exception:
                pass




def clean_problem_soup(soup: BeautifulSoup, base_url: str = "") -> str:
    
    """
    Extracts and sanitizes the problem text directly from the parsed page soup.
    """

    problem_div = soup.find('div', class_='problem_content')
    if not problem_div:
        return "Problem content could not be located."
        
    raw_html = str(problem_div)
    raw_html_content = html.unescape(raw_html)
    inner_soup = BeautifulSoup(raw_html_content, 'html.parser')
    
    # Standardize inline formatting tags into markdown text syntax
    for b in inner_soup.find_all(['b', 'strong']):
        b.replace_with(f"**{b.get_text()}**")
    for i in inner_soup.find_all(['i', 'em', 'var']):
        i.replace_with(f"*{i.get_text()}*")
        
    for br in inner_soup.find_all('br'):
        br.replace_with("\n")
    for p in inner_soup.find_all('p'):
        p.replace_with(f"\n\n{p.get_text()}\n\n")
        
        # Replace image tags with markdown image syntax using absolute URLs
    for img in inner_soup.find_all('img'):
        src = img.get('src')
        if src:
            absolute_url = urljoin(base_url, src) #type: ignore
            alt_text = img.get('alt', '')
            markdown_img = f"![{alt_text}]({absolute_url})"
        else:
            markdown_img = ''
        img.replace_with(markdown_img)

    # Convert download links (e.g., input files) to markdown links
    for a in inner_soup.find_all('a'):
        href = a.get('href')
        if not href:
            continue
        # Heuristic: consider links ending with common data file extensions or containing 'download'
        if any(href.lower().endswith(ext) for ext in ['.txt', '.zip', '.pdf', '.csv', '.json']) or 'download' in href.lower(): #type: ignore
            absolute_url = urljoin(base_url, href) #type: ignore
            link_text = a.get_text().strip() or href.split('/')[-1] #type: ignore
            markdown_link = f"[{link_text}]({absolute_url})"
            a.replace_with(markdown_link)
        else:
            # Leave other anchor tags unchanged (they may be internal navigation)
            pass

    pure_markdown = inner_soup.get_text()
    
    # Convert block math environments for VS Code
    block_pattern = r"\$*\\begin\{align\}(.*?)\\end\{align\}\$*"
    def normalize_block_math(match):
        inner_content = match.group(1).strip()
        return f"\n\n$$\n\\begin{{aligned}}\n{inner_content}\n\\end{{aligned}}\n$$\n\n"
    pure_markdown = re.sub(block_pattern, normalize_block_math, pure_markdown, flags=re.DOTALL)
    
    # Merge split ordinal suffixes (e.g. $12$th -> $12th$)
    ordinal_pattern = r"\$(\d+)\$(st|nd|rd|th)"
    pure_markdown = re.sub(ordinal_pattern, r"$\1\2$", pure_markdown, flags=re.IGNORECASE)
    
    return re.sub(r'\n{3,}', '\n\n', pure_markdown).strip()



def get_problem(problem_num: int) -> dict[str, Any]:

    url = f"https://projecteuler.net/problem={problem_num}"
    problem = {}
    
    try:
        
        # Try to use cached HTML first
        cached_html = _get_html(problem_num)
        
        
        if cached_html:
            soup = BeautifulSoup(cached_html, "html.parser")
            source = 'loaded'
        
        else:
            response = requests.get(url, impersonate="chrome")
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, "html.parser")
                
                # Cache the raw HTML for future runs
                _set_html(problem_num, response.text)
                source = 'downloaded'
                
                # Add a short pause if we're downloading
                time.sleep(1)
            
            else:
                print(f" ⚠️ Status Code {response.status_code} for Problem {problem_num}")
        
        problem["id"] = problem_num
        problem["title"] = get_title(soup)
        problem["markdown"] = clean_problem_soup(soup, url)
        problem["original_url"] = f"https://projecteuler.net/problem={problem_num}"
        
    except Exception as e:
        print(f" ❌ Error processing problem {problem_num}: {e}")

    print(f"Successfully {source}: Problem {problem_num} - {problem["title"]}")

    return problem




def create_euler_notebook(problem_num: int):
    

    # Set vars
    problem = get_problem(problem_num)
    nb = nbf.v4.new_notebook()
    cells = []
    
        
    # Setup Cell
    setup_text = "from euler import answer"
    cells.append(nbf.v4.new_code_cell(setup_text))
    
    
    # Add header to instructons
    header = f"<a id='problem-{problem['id']}'></a>\n#### [{problem['id']} | {problem['title']}]({problem['custom_url']})\n\n"
    
    # Add instructon text to instructions
    cells.append(nbf.v4.new_markdown_cell(header + str(problem['markdown'])))
    
    # Add magic command to solution cell
    cells.append(nbf.v4.new_code_cell(f"%%answer {problem_num} --abandon False\n\ndef solve_{problem['id']}():\n    pass"))
    
    nb['cells'] = cells
    filename = f"problems/{problem_num}_{problem['title']}.ipynb"
    with open(filename, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
        
    print(f"\nProblem file written: {filename}")



# # Ensure schema on module load and populate missing HTML
# _ensure_schema()
# _backfill_all_html()


# Create all sets
start = 50
end = 100


for question in range(1, end + 1):

    create_euler_notebook(question)
