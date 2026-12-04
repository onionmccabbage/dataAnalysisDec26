## Review 4 (Data analysis)

40 minutes until about 4:10 ish


* Create a new Jupyter Notebook and rename it 'review2_flights'
* read in external data (data/usa_flights_big.csv) into a data frame 
* show the description()
* show the dtypes ( use info() )
* find the mean flight time 

(e.g. something like this (be careful with column case):

print(df.groupby('AIRLINE') )[['DEPARTURE_DELAY']].count()) 

print(df.groupby('AIRLINE')[['DEPARTURE_DELAY']].min())

* Gather the data into a separate data frame for any single airline 
* e.g. DL_ = df[ df['AIRLINE']=='DL' ]

In the original flights data set, find:

* The number of flight records (i.e. count()) 
* The number of unique airlines (use df.nunique)
* How many unique aircraft are represented (tail number)


Optional: Consider how you can address the following challenges: ‐ On average, which airline is the most punctual ‐ Which airline arrives ahead of time most often ‐ Does flight duration appear to affect arrival punctuality more for some airlines than others ‐ Does time of day appear to affect departure punctuality across all flights ‐ Are the standard deviations of flight duration close to the standard deviations of flight distance

Find the mean delay for just the first 50 records in the dataset, then for all delays of 15 or more units
More Optional Explore the datasets available at https://www.kaggle.com/datasets Sign up for free and download a few data sets to analyse e.g. find statistical relationships between wealth and life expectancy Show the classic iris data set Show us what you work with in your own work with data (ML etc)