### Review Exercise 3

#### 50 minutes (until 2:50)

* In a new notebook, import the usual stuff then load in data from 'cohort_b.csv'
* Set the dates to be the index
* Explore with describe() and info()
* Make sure you have actual dates rather than string values
* Change the column headings using this:
* cols = ['high','low','first','last','num','exp'] # matches our other data
* Also load in the 'long_term.csv' and prepare it in the same way (date index, columns renamed)
* (you may need to download it from the 'data' folder in the repository)
* Consider the comparative statistics from these two data sources
  * compare mean, std etc. - are they subjectively similar or disparate?
  * how do the overall date ranges compare? (same or different)
* Use 'merge', 'join' or 'concat' to combine these two data sets
* Deal with the NaN values, either with dropna() or however you like
* Carry out some aggregate statistical analysis of this combined data

##### Optional
* Make a new DataFrame which contains only the data for 2012 from both data sources
* Use date_range, freq, reindex, rule and resample on this data (or on both entire data sets)
* Plot anything you like, (such as the Linear and Cubic values for 2012 data)
