from biriyani_processing import BiriyaniProcessing
from chinese_food_processing import ChineseFoodProcessing

def main():
    processer = BiriyaniProcessing()
    processer._run_template()

    chinese_processer = ChineseFoodProcessing()
    chinese_processer._run_template()

if __name__=='__main__':
    main()