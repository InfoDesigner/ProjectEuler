import requests
import re
from bs4 import BeautifulSoup
import time
from pathlib import Path


marimo_problem_template = '''
@app.cell
def _(mo):
    mo.md({title})
    return

@app.cell
def _(mo):
    mo.md({instructions})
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



def html_to_markdown(text: str) -> str:
    """Convert the problem fragment while preserving visible text and LaTeX."""
    soup = BeautifulSoup(text, 'html.parser')

    for tag in soup.find_all(['br', 'p', 'div']):
        tag.insert_before('\n')
        tag.insert_after('\n')

    return soup.get_text().strip()




def get_instructions(problem_number: int) -> str:
    """
    Downloads Project Euler problem descriptions
    """
    response = requests.get(
        f'https://projecteuler.net/minimal={problem_number}',
        timeout=30,
    )
    response.raise_for_status()
    return html_to_markdown(response.text)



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

    template = marimo_problem_template.format(
        prob_no=problem_number,
        title=repr(
            f'#### [{problem_number} | {get_title(problem_number)}]'
            f'(https://projecteuler.net/problem={problem_number})'
        ),
        instructions=repr(get_instructions(problem_number)),
    )

    return template



def create_notebook(from_num:int, to_num:int) -> None:
    
    """
    Creates a marimo notebook for Project Euler entries with
    pre-apportioned work areas and mostly formatted latex 
    instructions 
    """

    file_name = f"project_euler_{from_num}_to_{to_num}.py"
    file_path = Path().cwd() / file_name
    

    with open(file_path, 'w', encoding='utf-8') as file:
        # Add header
        file.write(header)

        # Add entries for each problem
        for i in range(from_num, to_num + 1):
            
            file.write(create_entry(i))
            
            # Adds a pause to limit api usage
            time.sleep(1)

        # Add footer
        file.write(footer)



create_notebook(from_num=75, to_num=100)