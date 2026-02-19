import requests
import re
from bs4 import BeautifulSoup
import time
from pathlib import Path


marimo_problem_template = '''
@app.cell
def _(mo):
    mo.md(r"""#### [{prob_no} | {title}](https:///projecteuler.net/problem={prob_no})""")
    return

@app.cell
def _(mo):
    mo.md(r"""{instructions}""")
    return

@app.cell
def _():
    return
'''

header = '''
import marimo

app = marimo.App()

'''

footer = '''
if __name__ == "__main__":
    app.run()'''



def remove_tags(text: str) -> str:
    """
    Removes html tags and other HTML from an input string
    """
    
    tag_replacements = re.compile(r'<[^>]+>')
    other_replacements = {'&lt;': '', '&amp;': '','\u2212': '' }

    # Remove tags
    txt = str(tag_replacements.sub('', text))

    # Remove other HTML
    for old_sub, new_sub in other_replacements.items():
        txt = txt.replace(old_sub, new_sub)

    return txt

def get_instructions(problem_number: int) -> str:
    """
    Downloads Project Euler problem descriptions
    """
    response = requests.get(f'https://projecteuler.net/minimal={problem_number}')

    if response.status_code == 200:
        data = response.text

    return remove_tags(data)

def get_title(problem_number: int) -> str:
    """
    Downloads Project Euler problem titles
    """

    # Pull the problem title
    response = requests.get(fr"https://projecteuler.net/problem={problem_number}")
    soup = BeautifulSoup(response.content, 'html.parser')

    # # Find the first 'p' tag
    title = soup.find('h2').get_text() # type: ignore

    return title

def create_entry(problem_number: int) -> str:
    """
    Downloads a Project Euler problem and creates 
    Marimo notebook cell entries for it's title, 
    it's instructions, and a work area to solve 
    the problem
    """

    template = marimo_problem_template.format(prob_no=problem_number, 
                                              title=get_title(problem_number), 
                                              instructions=get_instructions(problem_number))

    return template

def create_notebook(from_num:int, to_num:int) -> None:
    """
    Creates a marimo notebook for Project Euler entries with
    pre-apportioned work areas and mostly formatted latex 
    instructions 
    """

    file_name = f"project_euler_{from_num}_to_{to_num}.py"
    file_path = Path().cwd() / file_name
    

    with open(file_path, 'a') as file:
        # Add header
        file.write(header)

        # Add entries for each problem
        for i in range(from_num, to_num + 1):
            file.write(create_entry(i))
            # Adds a pause to limit api usage
            time.sleep(1)

        # Add footer
        file.write(footer)



# create_notebook(from_num=5, to_num=10)