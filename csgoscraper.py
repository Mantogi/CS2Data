import pandas as pd
from datetime import datetime
import numpy as np
import webbrowser
import time





df = pd.read_excel("C:/Users/Tim/Desktop/Programmieren/VsCode Python/CSGOscraper/data.xlsx",sheet_name="Kurse")





def make_new_column():
    df.rename(columns={"Aktueller Kurs":"Alter Kurs"},inplace=True)
    df.insert(loc=9,column="Aktueller Kurs",value=np.nan)
    df.loc[0,"Aktueller Kurs"] = heute
    df.loc[1,"Aktueller Kurs"] = "Euro/Kiste"


def scrape_data ():
    make_new_column()

    print("Hello i am searching for data")
    for i in range(2,df.shape[0]):
        url = df.loc[i,"Links"]
        if url is not np.nan:
            print(url)
            webbrowser.open(url)
            time.sleep(1)
            





# Current date time in local system
print(datetime.now().date())
heute = datetime.now().date()

#If row with this date does not already exist scrape the market values today
if (heute != df.iloc[0,9]):
    scrape_data()
else:
    pass


