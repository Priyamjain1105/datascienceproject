import os
from pathlib import Path
import logging


project_name = "datascience"

list_of_files = [
    ".github/workflows/.gitkeep", #we'll create the file for actions
    f"src/{project_name}/__init__.py", # we will create the src folder and convert it into the constructor to be able to imported anywhere
    f"src/{project_name}/components/__init__.py", # here we will save the files like transformation etc
    f"src/{project_name}/utils/__init__.py", # For generic functionality, common code called again anf again
    f"src/{project_name}/utils/common.py",# the file in which we'll wirte the components called again and again
    f"src/{project_name}/config/__init__.py",
    f"src/{project_name}/pipeline/__init__.py",
    f"src/{project_name}/entity/__init__.py",
    f"src/{project_name}/entity/config_entity.py",
    f"src/{project_name}/contants/__init__.py",
    "config/config.yaml",
    "params.yaml",
    "schema.yaml",
    "main.py",
    "Dockerfile",
    "setup.py",
    "research/research.ipynb",
    "templates/index.html",
    "app.py"
]
"""
We will have the training pipeline and the 
prediction pipeline, 

Training pipeline we will have all the training components running
and in the prediction pipeline 
"""

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split (filepath)
    
    if filedir!="":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating Directory {filedir} for the file: {filename}")
        
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath,"w") as f:
            pass
            logging.info(f"Creating empty file")
    else:
        logging.info(f"{filename} is already exist")