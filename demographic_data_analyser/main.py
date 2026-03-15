import pandas as pd 

from src.demographic_data_analyzer import DemographicDataAnalyser

def main():
    analyzer = DemographicDataAnalyser()
    analyzer.load_data('dataset.csv')
    analyzer.analyse_data()

main()