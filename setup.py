from setuptools import setup, find_packages



def get_req(path):

    list_modules=[]

    with open(path) as f:
        text=f.readlines()

        for x in text:
            list_modules.append(x.replace('\n',""))
        
        if "-e ." in list_modules:
            list_modules.remove("-e .")

    
    return list_modules




setup(
    name="predict_student_marks",
    version='0.0.1',
    author='krushna b',
    author_email='krushn@gmail.com',
    packages=find_packages(),
    install_requires=get_req('requirements.txt')

)