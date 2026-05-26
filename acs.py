from folktables import ACSDataSource, ACSIncome
import os  
script_dir = os.path.dirname(os.path.abspath(__file__))

data_source = ACSDataSource(survey_year='2018', horizon='1-Year', survey='person')

all_states = [
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA", "HI", "ID", "IL", 
    "IN", "IA", "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT", 
    "NE", "NV", "NH", "NJ", "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", 
    "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY", "PR"
]

acs_data = data_source.get_data(states=all_states, download=True)

X, y, g = ACSIncome.df_to_pandas(acs_data)

X['PINCP'] = y

filename = "ACSIncome_2018_US.csv"
output_path = os.path.join(script_dir, filename)

X.to_csv(output_path, index=False)

print(f"Success! Data saved to {output_path}")