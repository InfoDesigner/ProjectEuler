This repo helps you work on problems from [Project Euler](https://projecteuler.net).  It includes placeholder notebooks for solving the problems that include instructions and the ability to check/record your answers. It also includes a small website for navigating across all problems with a dashboard indicating which problems have been attempted/solved/abandoned, how fast the solution took to complete, the ability to search problems by their instructions, and individual pages for solved problems that shows an html version of the notebook file used to solve the problem (e.g. for a blog post on a problem, add markdown cells).

It includes:

* Precreated notebooks for all problems published so far that includes:
    * The problem description, accurately displayed using latex in almost all cases.
    * A magic cell command that will check/record your answers

* A website that:
    * Lets you browse/search problems by number/description/instruction text and links to directly open the jupyter notebook
    * Shows you a dashboard of which problems you've solved
    * For problems that you've solved, it will show you an exported copy of the notebook that you used to solve the problem
    * The website gets updated whenever a cell that contains the magic command is run and finds a correct answer


* An sqlite database that houses answers and provides a way to capture your own progress in solving these problems.
    * The primary way to interface with this is through the euler.py module and the `%%answer` magic cell command
    * Apply `@answer(answer_number)` to any function that returns your answer to check/record it if correct
    * Applying `@answer(answer_number, reveal=True)` once will toggle disclosure of answers by default.
    

Reusable functions that apply to multiple problems (looking at your prime numbers) are added to euler.py

All answers are kept in euler.db, an sqlite db with one table that lists answers for each problem.  


## Database
* Named 'euler.db'
* One table > problem_num (int) | answer (int) | status (fk:int) | runtime_sec (float)

## Problem Statuses
* Unstarted: Problem has not been started
* Incomplete: Problem was started, a correct solution was not found, work will continue torwards a solution.
* Completed: Problem was started, a correct solution was found
* Attempted: Problem was started, a correct solution was not found, work will not continue torwards a solution.

## Scope
* Uses a prebuilt site that updates well
* The notebook builder has a site that builds once the notebooks are finished
* The site updates every time the magic command/decorator updates


## Site
* Used as a way to keep track of work completed towards solving problems from [project euler](https://projecteuler.net).
* Separately, there is a process to create a jupyter notebook for each problem and a magic cell command to validate that the answer is correct/record it into euler.db, an sqlite file that houses the problem descriptions and completion details.
    * Problem descriptions can be pulled from here rather than projecteuler.net
* All ~1000 problems will be included on pages of 50 problems each similiar to [this](https://projecteuler.net/show=1)
    * Each batch page will show a completion chart for problems on the page
* Has pages for individual problems that will include:
    * Instructions
    * if an problem has been solved, it will also show the code used to solve the problem (probably an html version of the notebook file triggered on a validated answer from the magic command but I'm open to other ways)
* The ability to search across all problem text...e.g. "fibo" returns all the fibonacci problems
    * A zensical site might be the best way to build the entire site as it will implement search automatically



## Tasks
* Add a setup cell to each notebook
    * Add the %%magic import code into the setup cell
    * There also needs to be a generic import so that the website can include code for common functions
* Add the %%magic command to each code cell
* if a problem is completed, the content and code from the notebook used to solve it is added to the site. 



## Limitations/Contributions

### Problem Instructions
Most of the problem instructions translated very well from the source website (html + mathjax -> ipython + latex) but there are ~5-10% that have flaws.
* Contributions which increase the fidelity of these instructions are welcome.
    * These are most effectively applied using the notebook creator function rather than manually correcting individual problems but both are welcome.

### Answers
The included answers were sourced from [this repo](https://github.com/lucky-bai/projecteuler-solutions) and haven't been verified by Project Euler.

* Corrections to these answers are very welcome.  
    

## Tests



## Settings
hide_answers = 0
performance_target_sec = 60
root_directory = 
document_name