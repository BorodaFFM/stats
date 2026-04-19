# Chapter 1 of the book
# Mean, median etc
import pandas as pd

def trimmed_mean(input_list, p):
    """ Trimmed mean
        input_list is list with the numeric values
        p is number of values to skip in fraction e.g. 0.1
    """
    trim  = round(len(input_list) * p)
    trimmed_list = input_list[trim:-trim]
    mean = sum( trimmed_list / len(trimmed_list))
    return mean

if __name__ == '__main__':
    # Loading data
    df = pd.read_csv('data/state.csv')
    # Displaying first few rows
    #print(df.head())
    # Getting summary info
    #print(df.info())
    #for state in df['State']:
    #    print(f' State name is {state}')

# Mean
print(f' Mean of State population:  {round(df["Population"].mean())}')
print(f' Mean trimmed of State population:  {round(trimmed_mean(df["Population"].sort_values(), 0.1))}')
print(f' Median of State population:  {round(df["Population"].median())}')
exit
