import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

def mapping(Data):
    mapper = {}
    counter = 0
    for i in Data:
        mapper[i] = counter
        counter += 1
    return mapper






file = pd.read_csv('healthcare_dataset.csv')
print(file.head().to_string())
print(file.info())
print(file.describe())


print(file.columns)
print(file['Gender'].unique())
print(file['Blood Type'].unique())
print(file['Medical Condition'].unique())
print(file['Medication'].unique())
print(file['Test Results'].unique())
Gender = file['Gender'].value_counts()
Blood_Type = file['Blood Type'].value_counts()
Medical_Condition = file['Medical Condition'].value_counts()
Medication = file['Medication'].value_counts()
Test_Results = file['Test Results'].value_counts()



df = file[['Age',
    'Gender',
'Blood Type',
'Medical Condition',
'Admission Type',
'Medication',
# 'Billing Amount',
'Test Results']]
# print(df.head().to_string())
# print(df[['Gender','Blood Type']].value_counts())
# print(df['Blood Type'].value_counts())
#
# plt.pie(df[['Gender','Blood Type']].value_counts())
# plt.legend(df[['Gender','Blood Type']], loc='upper left')
# plt.show()


df['Gender'] = df['Gender'].map(mapping(df['Gender'].unique()))
df['Blood Type'] = df['Blood Type'].map(mapping(df['Blood Type'].unique()))
df['Medical Condition'] = df['Medical Condition'].map(mapping(df['Medical Condition'].unique()))
df['Admission Type'] = df['Admission Type'].map(mapping(df['Admission Type'].unique()))
df['Medication'] = df['Medication'].map(mapping(df['Medication'].unique()))
df['Test Results'] = df['Test Results'].map(mapping(df['Test Results'].unique()))
print(df.head())


result = df.corr()
print(result.to_string())