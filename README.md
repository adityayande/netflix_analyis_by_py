# Netflix Data Analysis using Python

## Description
This project analyzes Netflix Movies and TV Shows dataset using Python.
It focuses on data cleaning, visualization, and extracting meaningful insights.

## Tools Used
- Python
- Pandas
- NumPy
- Matplotlib

## Key Insights
- Comparison between Movies and TV Shows
- Year-wise content release trend
- Top content-producing countries
- Ratings distribution

## How to Run
1. Install dependencies:
   pip install -r requirements.txt
2. Run analysis:
   python analysis.py

## output

<class 'pandas.DataFrame'>
RangeIndex: 8807 entries, 0 to 8806
Data columns (total 12 columns):
 #   Column        Non-Null Count  Dtype
---  ------        --------------  -----
 0   show_id       8807 non-null   str
 1   type          8807 non-null   str
 2   title         8807 non-null   str
 3   director      6173 non-null   str
 4   cast          7982 non-null   str
 5   country       7976 non-null   str
 6   date_added    8797 non-null   str
 7   release_year  8807 non-null   int64
 8   rating        8803 non-null   str
 9   duration      8804 non-null   str
 10  listed_in     8807 non-null   str
 11  description   8807 non-null   str
dtypes: int64(1), str(11)
memory usage: 825.8 KB
None
Top 10 Countries:
 country
United States     2818
India              972
United Kingdom     419
Japan              244
South Korea        199
Canada             181
Spain              145
France             124
Mexico             110
Egypt              106
Name: count, dtype: int64

Ratings Distribution:
 rating
TV-MA       2931
TV-14       1930
R            788
TV-PG        773
PG-13        482
PG-13        482
PG           281
PG           281
TV-Y7        236
TV-Y         227
TV-G         190
NR            80
G             41
TV-Y7-FV       5
NC-17          3
PG           281
TV-Y7        236
TV-Y         227
TV-G         190
NR            80
G             41
TV-Y7-FV       5
NC-17          3
TV-Y         227
TV-G         190
NR            80
G             41
TV-Y7-FV       5
NC-17          3
NR            80
G             41
TV-Y7-FV       5
NC-17          3
TV-Y7-FV       5
NC-17          3
NC-17          3
UR             3
UR             3
74 min         1
84 min         1
74 min         1
84 min         1
84 min         1
66 min         1
Name: count, dtype: int64