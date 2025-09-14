from setuptools import find_packages,setup
from typing import List

HYPEN_E_DOT='e .'





def get_requierments(file_path:str)->List[str]:
    requierments = []
    with open(file_path)as file_obj:
        requierments=file_obj.readlines()
        requierments=[req.replace("\n","")for req in requierments]
        
        
        if HYPEN_E_DOT in requierments:
            requierments.remove(HYPEN_E_DOT)
        
        
        return requierments
        


setup(
    name="Diamond price prediction 3",
    version='0.0.4',
    author='Akash shukla',
    author_email='akash.shukla@gamil.com',
    install_requier = get_requierments('requierments.txt'),
    packages=find_packages()
    
)