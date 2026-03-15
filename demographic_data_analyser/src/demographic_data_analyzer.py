import pandas as pd

class DemographicDataAnalyser:
    def __init__(self,):
        self.data = None

    def load_data(self,data_file):
        try:
            self.data = pd.read_csv(data_file)
            print("Data loaded successfully.")
        except Exception as e:
            print(f"Error loading data: {e}")
    
    def categorize_age(self,age):
        if age < 30:
            return 'Young'
        elif 30 <= age < 60:
            return 'Middle-aged'
        else:
            return 'Senior'

    def analyse_data(self):
        if self.data is None:
            print("No data to analyze. Please load data first.")
            return

        race_counts = self.data['race'].value_counts()
        print("Race Counts:")
        print(race_counts)

        avg_age_of_men = self.data[self.data['sex'] == 'Male']['age'].mean()
        print(f"Average age of men: {avg_age_of_men}")

        percentage_bachelors = self.data[self.data['education'] == 'Bachelors'].shape[0] / self.data.shape[0] * 100
        print(f"Percentage with Bachelors degrees: {percentage_bachelors:.2f}%")

        advanced_education = self.data[self.data['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
        higher_education_rich = advanced_education[advanced_education['salary'] == '>50K'].shape[0] / advanced_education.shape[0] * 100
        print(f"Percentage with advanced education that earn >50K: {higher_education_rich:.2f}%")

        lower_education = self.data[~self.data['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
        lower_education_rich = lower_education[lower_education['salary'] == '>50K'].shape[0] / lower_education.shape[0] * 100
        print(f"Percentage without advanced education that earn >50K: {lower_education_rich:.2f}%")

        min_work_hours = self.data['hours-per-week'].min()
        print(f"Min work hours per week: {min_work_hours}")

        # percentage_min_workers_rich = self.data[self.data['hours-per-week'] == min_work_hours]['salary'].value_counts(normalize=True).get('>50K', 0) * 100

        salaries_min_workers = self.data[self.data['hours-per-week'] == min_work_hours]['salary']
        percentage_min_workers_rich = (salaries_min_workers == '>50K').mean() * 100
        print(f"Percentage of rich among those who work fewest hours: {percentage_min_workers_rich:.2f}%")

        rich = self.data[self.data['salary']=='>50K']
        percentage_by_country = rich.groupby('native-country').size() / self.data.groupby('native-country').size() * 100
        country_with_highest_percentage = percentage_by_country.idxmax()
        highest_percentage = round(percentage_by_country.max(), 1)
        print(f"Country with highest percentage of rich: {country_with_highest_percentage} ({highest_percentage}%)")

        rich_india = self.data[(self.data['salary'] == '>50K') & (self.data['native-country'] == 'India')]
        most_popular_occupation = rich_india['occupation'].value_counts().idxmax()
        print(f"Top occupations in India among those who earn >50K: {most_popular_occupation}")

        private_older = self.data[(self.data['workclass'] == 'Private') & (self.data['age'] > 50)]
        print(f"Number of private sector workers older than 50: {private_older.shape[0]}") 

        sorted_by_age = self.data.sort_values(by='age', ascending=False)
        print("Top 5 oldest individuals:")
        print(sorted_by_age[['age',  'education','salary']].head(5))

        count_by_workclass = self.data[self.data['salary']=='>50K']['workclass'].value_counts()
        print("Number of rich individuals by workclass:")
        print(count_by_workclass)

        avg_hours = self.data.groupby('education')['hours-per-week'].mean()
        avg_hours_sorted = avg_hours.sort_values(ascending=False)  
        print("Average hours per week by education level:")
        print(avg_hours_sorted)

       # Correct approach
        married_women = self.data[
            (self.data['marital-status'] == 'Married-civ-spouse') & 
            (self.data['sex'] == 'Female')
        ]
        percentage = married_women[married_women['salary'] == '>50K'].shape[0] / married_women.shape[0] * 100
        print(f"Percentage of married women who earn >50K: {percentage:.2f}%")


        self.data['age-category'] = self.data['age'].apply(self.categorize_age)
        age_category_counts = self.data['age-category'].value_counts()
        print("Age category counts:")
        print(age_category_counts)

        