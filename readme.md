## Data Analysis
### December 3,4,7 2026
Toby Dussek - Framework Training
* 9:30 start
* 11:00 break for 15 mins
* 12:30 lunch for 1 hr
* 3:00 break for 15 mins
* 4:30 end of day

### Thursday
> Welcome, introductions and tech check
  >  https://jupyter.org/try-jupyter
> course repository: https://github.com/onionmccabbage/dataAnalysisDec26
> All data used on this course is either already public or fictional
> Some recording is happening to support attendee needs
#### Python
> Ways to write Python
> Core data types and syntax in Python
> Flow control statements
> Defining and using functions
> The Python standard library and additional libraries
> review exercise
> after lunch: summarise the morning
> Working with data:
    > Iteration and list comprehensions
    - Accessing raw data (CSV, JSON)
    > Working with dates and times
> Basics of Object-Oriented Programming in Python
#### A slice of NumPy
- Working with NumPy arrays
- Essential operations with arrays
- Matrix operations
- Stats with NumPy

### Friday
> see other places we might use Python and Notebooks
  > Jupyter local
#### Playing with Pandas
- need idea about application
  - e.g. why function may or may not have brackets
> Working with table-like data in pandas
> Essential operations with Series and DataFrame objects
  > every dataframe is made up of columns which are Series (on data type)
> Loading data into DataFrame objects
> Understanding indexing and slicing
> Sort and filter
  > show local Jupyter and imports
  > load Excel into df
  > show renaming the column headings
  > filter the results
> most operations are not in-place operations
> Summary statistics for DataFrame objects: describe() or .mean .sum etc
> review exercise
> aggregating (agg)
> dates
> Data aggregation queries (groupby() method)
- Exploratory analysis of datasets
- JSON etc.

### Monday
- ensure examples have real world application
- resolve: how to display entire dataframe
  - pd.set_option('display.max_columns', None)
  - pd.set_option('display.max_rows', None)
- Alternatively:
  - with pd.option_context('display.max_rows', None,
                       'display.max_columns', None,
                       'display.precision', 3,
                       ):
      print(df)
#### More Pandas
> Cleaning data
> Data visualisation (charts)
> Join/merge operations with DataFrames
- Working with text data
> Working with Time Series data
> review exercise
#### Doing Databases
- SQL and pandas
- Working with relational databases
- SQL for Big Data in Python: PySpark, Polars and DuckDB

### Filter data
- then calculate a column with e.g. percentage

### Resources
- https://www.python.org/
- https://pandas.pydata.org/
- https://numpy.org/

#### End of course feedback
- we greatly value your feedback about this course
  - https://forms.cloud.microsoft/Pages/ResponsePage.aspx?id=e_W03kuia0Of7lReNqN5xj8zt_gN5ypBgnaPclXpL19UNUFCRThFUTM1WEhRR0ZDMUY1SEVDNDQxVy4u

