from model import ask_ai



def summarize(text):


    prompt=f"""

Create simple legal summary.

Include:

Main points
Important dates
Actions required


Document:

{text}


"""


    return ask_ai(prompt)