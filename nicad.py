import os

def run_nicad(repo_dir:str, repo_name:str) -> str:
    os.system('cd ./NiCad && ./nicad6 functions java ' + repo_dir)
    result_path =  f'{repo_dir}_functions-clones/{repo_name}_functions-clones-0.30-classes.xml'
    xml_result = open(result_path, 'r', encoding="utf-8").read()
    return xml_result